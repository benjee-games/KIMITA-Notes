"""Lokaler Integrationstest mit isoliertem Browserprofil."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path
from threading import Thread
from shutil import which
import unittest

from playwright.sync_api import sync_playwright, expect


class Notes(unittest.TestCase):
    def setUp(self):
        handler = partial(SimpleHTTPRequestHandler, directory=Path(__file__).resolve().parents[1] / 'web')
        server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = f'http://127.0.0.1:{server.server_port}/'
        runner = sync_playwright().start()
        self.addCleanup(runner.stop)
        self.context = runner.chromium.launch_persistent_context("", executable_path=which('chromium'))
        self.addCleanup(self.context.close)
        self.page = self.context.new_page()
        self.page.set_default_timeout(7000)

    def test_manifest_and_layout(self):
        page = self.page
        page.goto(self.url)
        for width in (320, 768, 1280):
            page.set_viewport_size(dict(width=width, height=720))
            self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
        session = self.context.new_cdp_session(page)
        manifest = session.send('Page.getAppManifest')
        self.assertEqual(manifest['errors'], [])
        self.assertEqual(session.send('Page.getInstallabilityErrors')['installabilityErrors'], [])
        sizes = page.evaluate("""async () => {
          const manifest = await (await fetch(document.querySelector('link[rel=manifest]').href)).json();
          return Promise.all(manifest.icons.map(async icon => {
            const image = new Image();
            image.src = icon.src;
            await image.decode();
            return [image.naturalWidth, image.naturalHeight];
          }));
        }""")
        self.assertEqual(sizes, [[192, 192], [512, 512]])

    def test_offline_restart(self):
        page = self.page
        page.goto(self.url)
        expect(page.locator('#offline')).to_contain_text('Offline verfügbar')
        page.locator('textarea').fill('Test ÄÖÜ')
        page.get_by_role('button').click()
        expect(page.locator('#status')).to_have_text('Lokal gespeichert')
        page.close()
        self.context.set_offline(True)
        page = self.context.new_page()
        page.goto(self.url)
        expect(page.locator('textarea')).to_have_value('Test ÄÖÜ')
        page.locator('textarea').fill('')
        page.get_by_role('button').click()
        expect(page.locator('#status')).to_have_text('Lokal gespeichert')
        page.reload()
        expect(page.locator('textarea')).to_be_enabled()
        expect(page.locator('textarea')).to_have_value('')

    def test_storage_unavailable(self):
        self.page.add_init_script("Object.defineProperty(window, 'indexedDB', {value: undefined})")
        self.page.goto(self.url)
        expect(self.page.locator('#status')).to_contain_text('nicht verfügbar')
        expect(self.page.locator('button')).to_be_disabled()


if __name__ == '__main__':
    unittest.main()
