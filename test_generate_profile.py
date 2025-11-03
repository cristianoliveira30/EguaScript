from cupp import read_config, generate_wordlist_from_profile
import os

# load config (assumes cupp.cfg is in same dir)
read_config(os.path.join(os.path.dirname(os.path.realpath(__file__)), 'cupp.cfg'))

profile = {
    'name': 'andrei',
    'surname': 'santos',
    'nick': 'ndr_sant',
    'birthdate': '28112002',
    'wife': '',
    'wifen': '',
    'wifeb': '30082004',
    'kid': '',
    'kidn': '',
    'kidb': '',
    'pet': 'lana',
    'company': 'tudo conveniencia',
    # words chosen as in your test (safado and a plus character)
    'words': ['safado', '+'],
    'spechars1': 'y',
    'randnum': 'y',
    'leetmode': 'y'
}

print('[*] Generating wordlist for test profile...')
generate_wordlist_from_profile(profile)
print('[*] Done. Output file:', profile['name'] + '.txt')

# quick check for specific password
out = profile['name'] + '.txt'
if os.path.isfile(out):
    with open(out, 'r', encoding='utf-8', errors='ignore') as f:
        data = f.read()
        target = 'SantoS828+'
        if target in data:
            print('[+] Found expected password:', target)
        else:
            # show close matches
            if 'SantoS828' in data:
                print('[!] Found SantoS828 but not with trailing +')
            else:
                print('[!] Did not find SantoS828 or SantoS828+')
else:
    print('[!] Output file not found')
