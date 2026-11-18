import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('rotation', str(Path(__file__).with_name('ppp-dns-rotate.py')))
rotation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rotation)


class DualStackTest(unittest.TestCase):
    def test_ipcp_then_ipv6_selects_once(self):
        state = {}
        first, changed = rotation.reserve(state, 'ppp0', 'launch-A1', 'MAC-A')
        self.assertTrue(changed)
        self.assertEqual(first['dns4'], '30.0.0.10, 30.0.0.30')
        self.assertEqual(rotation.select(state, 'ppp0', 'ipv6-A1', 'MAC-A', 'launch-A1'),
                         (rotation.SERVERS[0], True))
        self.assertEqual(rotation.select(state, 'ppp0', 'ipv6-A1', 'MAC-A', 'launch-A1'),
                         (rotation.SERVERS[0], False))
        duplicate, changed = rotation.reserve(state, 'ppp0', 'launch-A1', 'MAC-A')
        self.assertFalse(changed)
        self.assertEqual(duplicate['dns4'], first['dns4'])
        second, _ = rotation.reserve(state, 'ppp3', 'launch-A2', 'MAC-A')
        self.assertEqual(second['dns4'], '30.0.0.20, 30.0.0.40')
        self.assertEqual(rotation.select(state, 'ppp3', 'ipv6-A2', 'MAC-A', 'launch-A2'),
                         (rotation.SERVERS[1], True))

    def test_ipv4_only_sessions_rotate_and_peers_stay_independent(self):
        state = {}
        rotation.reserve(state, 'ppp0', 'launch-A1', 'MAC-A')
        rotation.reserve(state, 'ppp1', 'launch-B1', 'MAC-B')
        a, _ = rotation.reserve(state, 'ppp2', 'launch-A2', 'MAC-A')
        b, _ = rotation.reserve(state, 'ppp1', 'launch-B1', 'MAC-B')
        self.assertEqual(a['dns4'], rotation.IPV4[1])
        self.assertEqual(b['dns4'], rotation.IPV4[0])

    def test_upgrade_preserves_previous_ipv6_history(self):
        state = {'clients': {'MAC-A': {'dns': rotation.SERVERS[1]}}, 'sessions': {}}
        record, _ = rotation.reserve(state, 'ppp0', 'launch-A1', 'MAC-A')
        self.assertEqual(record['dns'], rotation.SERVERS[0])
        self.assertEqual(record['dns4'], rotation.IPV4[0])

    def test_late_ipv6_callback_cannot_rewind_same_mac_counter(self):
        state = {}
        rotation.reserve(state, 'ppp0', 'launch-A1', 'MAC-A')
        rotation.reserve(state, 'ppp1', 'launch-A2', 'MAC-A')
        rotation.select(state, 'ppp0', 'ipv6-A1', 'MAC-A', 'launch-A1')
        self.assertEqual(state['clients']['MAC-A']['launch'], 'launch-A2')
        next_record, _ = rotation.reserve(state, 'ppp2', 'launch-A3', 'MAC-A')
        self.assertEqual(next_record['dns'], rotation.SERVERS[0])


if __name__ == '__main__':
    unittest.main()
