import unittest
from rtl import render, plain, runs

class ReadingDirection(unittest.TestCase):
    def test_punctuation(self):
        self.assertEqual(list(runs('شبکهٔ IP.')), [('شبکهٔ ',False),('IP',True),('.',False)])
        for term in ['Cloud Native','Batch Processing','DataFrame','TCP/IP','N+1 Query','$lookup','Local-first','KùzuDB','S3','O(n)','O(log n)','B+','tail -n 1']:
            text=f'متن {term} (توضیح فارسی)، ادامه.'
            self.assertIn(f'<span dir="ltr">{term}</span> (توضیح فارسی)،',render(text))
            self.assertIn(text,[plain(x) for x in render(text).splitlines()])

    def test_repeat_and_edit(self):
        text=render('متن \u2066SQL\u2069\u200f و HTTP')
        self.assertEqual(render(text),text)
        edited=render(text.replace('متن','متن Data Lake و'))
        self.assertIn('<span dir="ltr">Data Lake</span>',edited)

    def test_table_and_image(self):
        md='|نام|Cloud Native|\n|---|---|\n|کلید|A-1|\n\n![عنوان SQL](../../figures/01-01.png)'
        self.assertIn('|نام|<span dir="ltr">Cloud Native</span>|',render(md))
        self.assertIn(md.splitlines()[-1],render(md))
        self.assertIn('<div dir="ltr" align="left">',render('[1] Source.'))

if __name__ == "__main__":
    unittest.main()
