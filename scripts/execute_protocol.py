import os, sys, json, datetime
# Ensure project root is in path
ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sigelin.settings')
import django
django.setup()
import xmlrunner
from django.conf import settings
from django.test.utils import get_runner
timestamp = datetime.datetime.now().isoformat().replace(':','_')
reports_dir = os.path.join(ROOT, 'reports')
os.makedirs(reports_dir, exist_ok=True)
output_file = os.path.join(reports_dir, f'junit-results_{timestamp}.xml')
# Use Django DiscoverRunner but with xmlrunner for junit xml
TestRunner = get_runner(settings)
runner = TestRunner(verbosity=2)
# xmlrunner integration: run tests and write xml
try:
    result = xmlrunner.XMLTestRunner(output=reports_dir).run(runner.build_suite([]))
    # Build summary
    summary = {
        'timestamp': timestamp,
        'testsRun': result.testsRun,
        'errors': len(result.errors),
        'failures': len(result.failures),
        'skipped': len(result.skipped) if hasattr(result, 'skipped') else 0
    }
except Exception as e:
    summary = {'timestamp': timestamp, 'error': str(e)}
# Save summary
with open(os.path.join(reports_dir, f'protocol_{timestamp}.json'), 'w', encoding='utf-8') as f:
    json.dump(summary, f, indent=2)
print('Protocol summary written to reports/')
