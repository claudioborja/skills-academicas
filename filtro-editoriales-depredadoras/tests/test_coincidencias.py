import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_editorial_risk import match_score

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'check_editorial_risk.py'

class MatchTests(unittest.TestCase):
    def test_generic_journal_words_do_not_match(self):
        self.assertIsNone(match_score('International Journal of Medicine','International Journal of Chemistry'))

    def test_short_generic_query_does_not_match(self):
        self.assertIsNone(match_score('Journal','International Journal of Medicine'))

    def test_exact_and_distinctive_containment_still_match(self):
        self.assertEqual(match_score('Editorial Álamo','Editorial Alamo'),'exact')
        self.assertEqual(match_score('Editorial Alamo','Editorial Alamo Publishing'),'partial')

    def test_quoted_csv_name_with_commas_matches_direct_query(self):
        name = 'World Academy of Science, Engineering and Technology'
        command = [sys.executable, '-B', str(SCRIPT), '--json']
        direct = subprocess.run([*command, name], capture_output=True, text=True)
        self.assertEqual(direct.returncode, 0, direct.stderr)
        self.assertEqual(json.loads(direct.stdout)['matches'][0]['score'], 'exact')

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sources.csv'
            with path.open('w', encoding='utf-8', newline='') as stream:
                csv.writer(stream).writerow([name, 'unused metadata'])
            original = path.read_bytes()
            batch = subprocess.run(
                [*command, '--file', str(path)], capture_output=True, text=True
            )
            self.assertEqual(path.read_bytes(), original)

        self.assertEqual(batch.returncode, direct.returncode, batch.stderr)
        self.assertEqual(batch.stderr, direct.stderr)
        self.assertEqual(json.loads(batch.stdout), json.loads(direct.stdout))

    def test_txt_lines_and_unquoted_csv_first_column_keep_the_same_results(self):
        names = ['WASET', 'OMICS Publishing Group']
        command = [sys.executable, '-B', str(SCRIPT), '--json', '--file']
        with tempfile.TemporaryDirectory() as directory:
            for extension, content in (
                ('txt', '\n'.join(names) + '\n'),
                ('csv', ''.join(f'{name},unused metadata\n' for name in names)),
                ('csv', ''.join(f'{name};\n' for name in names)),
            ):
                with self.subTest(extension=extension):
                    path = Path(directory) / f'sources.{extension}'
                    path.write_text(content, encoding='utf-8')
                    result = subprocess.run(
                        [*command, str(path)], capture_output=True, text=True
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stderr, '')
                    self.assertEqual(path.read_text(encoding='utf-8'), content)
                    queries = json.loads(result.stdout)['results']
                    self.assertEqual([item['query'] for item in queries], names)
                    self.assertEqual([item['decision'] for item in queries], ['review', 'review'])
