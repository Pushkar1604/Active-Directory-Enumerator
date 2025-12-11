Active Directory Enumerator (LAB ONLY)
-------------------------------------
Enumerates users and groups via LDAP. Requires valid credentials. Use only in controlled lab or with written permission.

Install & Run: 
--------------------------------------


cd ad_enum
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python ad_enum.py --host dc.lab.local --user "LAB\\svc_account" --password 'yourpassword' --use_ssl

