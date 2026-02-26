"""This file is a testing suite for credit_card_validator.py."""

import unittest
from credit_card_validator import credit_card_validator


class TestCase(unittest.TestCase):
    """Represents a testing suite for credit_card_validator.py."""

    def test1(self):
        """Verifies card w/ length 0; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator(''))

    def test2(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('36921734058344'))

    def test3(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('36921734058345'))

    def test4(self):
        """Verifies Visa w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('46921734058342'))

    def test5(self):
        """Verifies Visa w/ invalid length, valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('46921734058343'))

    def test8(self):
        """Verifies Amex w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('34921734058346'))

    def test9(self):
        """Verifies Amex w/ invalid length, valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('34921734058347'))

    def test10(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('35921734058345'))

    def test11(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('35921734058346'))

    def test12(self):
        """Verifies Amex w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('37921734058343'))

    def test13(self):
        """Verifies Amex w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('37921734058344'))

    def test14(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('38921734058342'))

    def test15(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('38921734058343'))

    def test16(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('51921734058344'))

    def test17(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('51921734058345'))

    def test18(self):
        """Verifies MC w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('55921734058340'))

    def test19(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('55921734058341'))

    def test24(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('22211734058346'))

    def test25(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('22211734058347'))

    def test26(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('27201734058342'))

    def test27(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('27201734058343'))

    def test28(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('27211734058341'))

    def test29(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('27211734058342'))

    def test32(self):
        """Verifies Visa w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('472117340158344'))

    def test33(self):
        """Verifies Visa w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('472117340158345'))

    def test36(self):
        """Verifies Amex w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('342117340158342'))

    def test37(self):
        """Verifies Amex w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('342117340158343'))

    def test38(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('352117340158341'))

    def test39(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('352117340158340'))

    def test38(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('352117340158341'))

    def test40(self):
        """Verifies Amex w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('372117340158345'))

    def test41(self):
        """Verifies Amex w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('372117340158346'))

    def test44(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('512117340158346'))

    def test45(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('512117340158347'))

    def test46(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('552117340158347'))

    def test47(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('552117340158348'))

    def test52(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('222117340158347'))

    def test53(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('222117340158348'))

    def test54(self):
        """Verifies MC w/ invalid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('272017340158348'))

    def test55(self):
        """Verifies MC w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('272017340158349'))

    def test56(self):
        """Verifies card w/ invalid length, invalid prefix, invalid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('272117340158346'))

    def test57(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('272117340158347'))

    def test60(self):
        """Verifies Visa w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('4721178340158347'))

    def test61(self):
        """Verifies Visa w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('4721178340158348'))

    def test64(self):
        """Verifies Amex w/ invalid length, invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('3421178340158342'))

    def test65(self):
        """Verifies Amex w/ invalid length and valid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('3421178340158343'))

    def test72(self):
        """Verifies MC w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('5121178340158340'))

    def test73(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('5121178340158341'))

    def test74(self):
        """Verifies MC w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('5521178340158346'))

    def test75(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('5521178340158347'))

    def test80(self):
        """Verifies MC w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('2221178340158346'))

    def test81(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('2221178340158347'))

    def test82(self):
        """Verifies MC w/ valid length and invalid checksum; returns False.
        Picked using Category Partition Testing.
        """
        self.assertFalse(credit_card_validator('2720178340158342'))

    def test83(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked using Category Partition Testing.
        """
        self.assertTrue(credit_card_validator('2720178340158343'))

    def test84(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked manually by checking possible range errors.
        """
        self.assertTrue(credit_card_validator('5320178340158340'))

    def test85(self):
        """Verifies MC w/ valid length and valid checksum; returns True.
        Picked manually by checking possible range errors.
        """
        self.assertTrue(credit_card_validator('2521178340158344'))

    def test86(self):
        """Verifies card w/ invalid prefix, invalid length, valid checksum.
        Returns False. Picked manually by checking possible range errors.
        """
        self.assertFalse(credit_card_validator('352117834015832'))

    def test87(self):
        """Verifies Visa w/ invalid length and valid checksum. Returns True.
        Picked manually by checking possible checksum false-positives.
        """
        self.assertTrue(credit_card_validator('4222222222222'))

    def test88(self):
        """Verifies MC w/ valid length and valid checksum.
        Returns True. Picked manually by checking possible range errors.
        """
        self.assertTrue(credit_card_validator('5421178340158322'))

    def test89(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked manually by checking possible range errors.
        """
        self.assertFalse(credit_card_validator('2721173401583470'))

    def test90(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked manually by checking possible range errors.
        """
        self.assertFalse(credit_card_validator('2220173401583476'))

    def test91(self):
        """Verifies Visa w/ invalid length and valid checksum.
        Returns False. Picked manually by checking possible length errors.
        """
        self.assertFalse(credit_card_validator('47211783401583486'))

    def test92(self):
        """Verifies card w/ invalid length, invalid prefix, valid checksum.
        Returns False. Picked manually by checking possible edge cases.
        """
        self.assertFalse(credit_card_validator('0000000000000000'))

    def test93(self):
        """Verifies Visa w/ invalid length and valid checksum.
        Returns False. Picked manually by checking possible edge cases.
        """
        self.assertFalse(credit_card_validator('4'))

    def test94(self):
        """Verifies card w/ invalid length and valid checksum.
        Returns False. Picked manually by checking possible range errors.
        """
        self.assertFalse(credit_card_validator('5621173401583474'))

    def test95(self):
        """Verifies Visa w/ invalid length and invalid checksum.
        Returns False. Picked manually by checking possible length errors.
        """
        self.assertFalse(credit_card_validator('47211783401583485'))


if __name__ == '__main__':
    unittest.main()
