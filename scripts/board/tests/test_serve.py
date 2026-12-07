"""Tests for serve.py. Standard library only.

Starts the server as a subprocess on a free port, on a small temp folder,
and checks what it serves and what it refuses.

Run: python -m unittest discover -s <this folder> -v
"""

import http.client
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "serve.py")


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class ServeCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(cls.tmp.name, "board"))
        with open(os.path.join(cls.tmp.name, "board", "lanes.json"), "w") as f:
            f.write('{"lanes": []}')
        cls.port = free_port()
        env = dict(os.environ, AGENTS_OS_ROOT=cls.tmp.name)
        cls.proc = subprocess.Popen([sys.executable, "-I", SCRIPT, str(cls.port)], env=env,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", cls.port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.1)

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=10)
        cls.tmp.cleanup()

    def get(self, path, host=None, method="GET"):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        conn.putrequest(method, path, skip_host=True)
        if host is not None:
            conn.putheader("Host", host)
        conn.endheaders()
        r = conn.getresponse()
        body = r.read()
        conn.close()
        return r, body

    def test_serves_a_file(self):
        r, body = self.get("/board/lanes.json", "127.0.0.1:%d" % self.port)
        self.assertEqual(r.status, 200)
        self.assertEqual(body, b'{"lanes": []}')
        self.assertEqual(r.getheader("Cache-Control"), "no-store")

    def test_localhost_name_allowed(self):
        self.assertEqual(self.get("/board/lanes.json", "localhost:%d" % self.port)[0].status, 200)
        self.assertEqual(self.get("/board/lanes.json", "LOCALHOST")[0].status, 200)

    def test_head_allowed(self):
        r, body = self.get("/board/lanes.json", "127.0.0.1", method="HEAD")
        self.assertEqual(r.status, 200)
        self.assertEqual(body, b"")

    def test_other_host_refused(self):
        for host in ("evil.example", "evil.example:%d" % self.port, "127.0.0.1.evil.example",
                     "localhost.evil.example:%d" % self.port, "127.0.0.1:x", ""):
            r, body = self.get("/board/lanes.json", host)
            self.assertEqual(r.status, 403, host)
            self.assertNotIn(b"lanes", body)

    def test_no_host_refused(self):
        self.assertEqual(self.get("/board/lanes.json")[0].status, 403)
        self.assertEqual(self.get("/board/lanes.json", "evil.example", method="HEAD")[0].status, 403)

    def test_missing_file_is_404(self):
        self.assertEqual(self.get("/nope.json", "127.0.0.1")[0].status, 404)

    def test_cannot_leave_the_folder(self):
        r, body = self.get("/../../../../etc/hosts", "127.0.0.1")
        self.assertEqual(r.status, 404)

    def test_not_reachable_from_the_network(self):
        # this computer's own network address must not answer: only 127.0.0.1 listens
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            probe.connect(("192.0.2.1", 9))  # picks the outward address; sends nothing
            address = probe.getsockname()[0]
        except OSError:
            address = "127.0.0.1"
        finally:
            probe.close()
        if address.startswith("127."):
            self.skipTest("no network address on this computer")
        with self.assertRaises(OSError):
            socket.create_connection((address, self.port), timeout=2).close()


if __name__ == "__main__":
    unittest.main()
