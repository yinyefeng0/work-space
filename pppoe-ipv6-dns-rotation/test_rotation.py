import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('rotation', str(Path(__file__).with_name('ppp-dns-rotate.py')))
rotation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rotation)


class RotationTest(unittest.TestCase):
    def test_duplicate_callbacks_and_other_peer_do_not_rotate(self):
        state = {}
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A1', 'MAC-A'), (rotation.SERVERS[0], True))
        self.assertEqual(rotation.select(state, 'ppp1', 'session-B1', 'MAC-B'), (rotation.SERVERS[0], True))
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A1', 'MAC-A'), (rotation.SERVERS[0], False))
        self.assertEqual(rotation.select(state, 'ppp1', 'session-B2', 'MAC-B'), (rotation.SERVERS[1], True))
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A1', 'MAC-A'), (rotation.SERVERS[0], False))

    def test_peer_switches_interface_and_state_survives_restart(self):
        state = {}
        rotation.select(state, 'ppp0', 'session-A1', 'MAC-A')
        state = rotation.json.loads(rotation.json.dumps(state))
        self.assertEqual(rotation.select(state, 'ppp2', 'session-A2', 'MAC-A'), (rotation.SERVERS[1], True))
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A3', 'MAC-A'), (rotation.SERVERS[0], True))

    def test_upgrade_keeps_current_group(self):
        state = {'sessions': {'ppp0': {'token': 'session-A1', 'client': 'MAC-A', 'dns': '2010::1'}},
                 'clients': {'MAC-A': {'dns': '2010::1'}}}
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A1', 'MAC-A'), (rotation.SERVERS[0], True))
        self.assertEqual(rotation.select(state, 'ppp0', 'session-A1', 'MAC-A'), (rotation.SERVERS[0], False))
        self.assertEqual(rotation.select(state, 'ppp2', 'session-A2', 'MAC-A'), (rotation.SERVERS[1], True))


if __name__ == '__main__':
    unittest.main()
