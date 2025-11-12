import os, sys, json
ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sigelin.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
reports_dir = os.path.join(ROOT, 'reports')
expected_path = os.path.join(ROOT, 'tests', 'fixtures', 'expected_data.json')
if not os.path.exists(expected_path):
    print('Expected fixture missing:', expected_path)
    sys.exit(2)
expected = json.load(open(expected_path, 'r', encoding='utf-8'))
issues = []
# Validate minimum user count
min_users = expected.get('min_user_count', 1)
actual_user_count = User.objects.count()
if actual_user_count < min_users:
    issues.append(f'User count {actual_user_count} < expected {min_users}')
# Validate presence of sample user email
sample_email = expected.get('sample_user_email')
if sample_email:
    exists = User.objects.filter(email=sample_email).exists()
    if not exists:
        issues.append(f'Sample user with email {sample_email} not found')
# Save validation report
os.makedirs(reports_dir, exist_ok=True)
out = {'issues': issues, 'actual_user_count': actual_user_count}
out_path = os.path.join(reports_dir, 'validation_report.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
if issues:
    print('VALIDATION FAILED. See', out_path)
    for it in issues:
        print('-', it)
    sys.exit(1)
else:
    print('VALIDATION PASSED. See', out_path)
    sys.exit(0)
