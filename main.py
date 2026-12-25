from generate import create_password
from proverka import check_dlina

p = create_password()
print(check_dlina(p))