"""Regression checks for the offline kit. Generated with OpenAI Codex."""
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from unittest import TestCase, main
from unittest.mock import patch

import start


class KitTest(TestCase):
    def test_release_page(self):
        with start.make_server() as server:
            worker = Thread(target=server.serve_forever, args=(0.05,), daemon=True)
            worker.start()
            try:
                conn = HTTPConnection('127.0.0.1', server.server_port, timeout=5)
                try:
                    conn.request('GET', '/')
                    response = conn.getresponse()
                    self.assertEqual(response.status, 200)
                    self.assertEqual(response.read(), Path(start.__file__).with_name('index.html').read_bytes())
                finally:
                    conn.close()
            finally:
                server.shutdown()
                worker.join()

    def test_changed_page_rejected(self):
        page = Path(start.__file__).with_name('index.html').read_bytes()
        with patch.object(Path, 'read_bytes', return_value=page + b' '):
            with self.assertRaisesRegex(ValueError, 'original SplitStub'):
                with start.make_server():
                    pass


if __name__ == '__main__':
    main()
