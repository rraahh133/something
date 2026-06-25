# Source Generated with Decompyle++
# File: auto_gmail_creator.pyc (Python 3.13)

CONFIG_DIR = 'config'
DATA_DIR = 'data'
import sys
import os
sys.path.insert(0, CONFIG_DIR)
from config import YOUR_BIRTHDAY, YOUR_GENDER, YOUR_PASSWORD, FIVESIM_API_KEY, FIVESIM_COUNTRY, FIVESIM_OPERATOR, USE_ARABIC_NAMES, NAMES_FILE
if YOUR_PASSWORD:
    pass
if FIVESIM_API_KEY:
    pass
if not FIVESIM_API_KEY:
    fivesim_file = os.path.join(CONFIG_DIR, '5sim_config.txt')
    f = None(fivesim_file, 'r', encoding = 'utf-8')
    FIVESIM_API_KEY = f.read().strip()
None(None, None)
your_birthday = YOUR_BIRTHDAY
your_gender = YOUR_GENDER

def load_user_agents():
    '''Load user agents from config/user_agents.txt file'''
    user_agents_list = []
    user_agents_file = os.path.join(CONFIG_DIR, 'user_agents.txt')
    f = open(user_agents_file, 'r', encoding = 'utf-8')
    for line in f:
        line = line.strip()
        if line:
            pass
        if not line:
            continue
        if line.startswith('#'):
            pass
        if line.startswith('#'):
            continue
        user_agents_list.append(line)
    None(None, None)
    if user_agents_list:
        pass
    if user_agents_list:
        pass
    return user_agents_list
    return get_default_user_agents()
    if None:
        pass
    with None:
        if None:
            pass
    if not None:
        pass
    continue
    if None:
        pass
    if FileNotFoundError:
        pass
    return 


def get_default_user_agents():
    '''Default user agents fallback'''
    return [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36']

user_agents = None()

def load_names_from_file():
    '''Load names from names.txt file'''
    names_list = []
    if os.path.exists(NAMES_FILE):
        pass
    names_file = NAMES_FILE if os.path.exists(NAMES_FILE) else os.path.join(DATA_DIR, 'names.txt')
    f = open(names_file, 'r', encoding = 'utf-8')
    for line in f:
        line = line.strip()
        if line:
            pass
        if not line:
            continue
        if line.startswith('#'):
            pass
        if line.startswith('#'):
            continue
        if ' ' in line:
            names_list.append(line)
            continue
        names_list.append(line)
    None(None, None)
    return names_list
    if None:
        pass
    with None:
        if None:
            pass
    if not None:
        pass
    return names_list
    if None:
        pass
    if FileNotFoundError:
        pass
    return 

names_list = None()
arabic_first_names = []
arabic_last_names = []
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
import random
import time
import requests
from unidecode import unidecode
import uuid
from fp.fp import FreeProxy
import os
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.live import Live
from rich.text import Text
import json
import threading
from datetime import datetime
from selenium.webdriver import ActionChains
import re
from bs4 import BeautifulSoup
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
import platform
import sys
import subprocess
import zipfile
import shutil
import string
from selenium.webdriver.support.select import Select
console = None()
CONFIG = {
    'version': '2.0.0',
    'theme_color': 'cyan',
    'secondary_color': 'magenta',
    'success_color': 'green',
    'error_color': 'red',
    'warning_color': 'yellow' }

def get_matrix_animation():
    '''Matrix-style code rain animation frames'''
    frames = []
    chars = '01ΓûêΓûôΓûÆΓûæ'
    for i in range(4):
        frame = ''
        for _ in range(3):
            for None in :
                pass
            random.choice
            , [], None(_,) = ''.join, range(40)
            frame += f'''[][/]\n'''
        frames.append(frame)
    return frames
    


def show_beautiful_banner():
    '''Display a beautiful banner with animations'''
    banner = f'''\n[]\nΓûêΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓòù   ΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓòùΓûêΓûêΓòù         ΓûêΓûêΓûêΓûêΓûêΓûêΓòùΓûêΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓûêΓûêΓòù \nΓûêΓûêΓòöΓòÉΓòÉΓòÉΓòÉΓò¥ΓûêΓûêΓûêΓûêΓòù ΓûêΓûêΓûêΓûêΓòæΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòùΓûêΓûêΓòæΓûêΓûêΓòæ        ΓûêΓûêΓòöΓòÉΓòÉΓòÉΓòÉΓò¥ΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòùΓûêΓûêΓòöΓòÉΓòÉΓòÉΓòÉΓò¥ΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòùΓòÜΓòÉΓòÉΓûêΓûêΓòöΓòÉΓòÉΓò¥ΓûêΓûêΓòöΓòÉΓòÉΓòÉΓûêΓûêΓòùΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòù\nΓûêΓûêΓòæ  ΓûêΓûêΓûêΓòùΓûêΓûêΓòöΓûêΓûêΓûêΓûêΓòöΓûêΓûêΓòæΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòæΓûêΓûêΓòæΓûêΓûêΓòæ        ΓûêΓûêΓòæ     ΓûêΓûêΓûêΓûêΓûêΓûêΓòöΓò¥ΓûêΓûêΓûêΓûêΓûêΓòù  ΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòæ   ΓûêΓûêΓòæ   ΓûêΓûêΓòæ   ΓûêΓûêΓòæΓûêΓûêΓûêΓûêΓûêΓûêΓòöΓò¥\nΓûêΓûêΓòæ   ΓûêΓûêΓòæΓûêΓûêΓòæΓòÜΓûêΓûêΓòöΓò¥ΓûêΓûêΓòæΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòæΓûêΓûêΓòæΓûêΓûêΓòæ        ΓûêΓûêΓòæ     ΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòùΓûêΓûêΓòöΓòÉΓòÉΓò¥  ΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòæ   ΓûêΓûêΓòæ   ΓûêΓûêΓòæ   ΓûêΓûêΓòæΓûêΓûêΓòöΓòÉΓòÉΓûêΓûêΓòù\nΓòÜΓûêΓûêΓûêΓûêΓûêΓûêΓòöΓò¥ΓûêΓûêΓòæ ΓòÜΓòÉΓò¥ ΓûêΓûêΓòæΓûêΓûêΓòæ  ΓûêΓûêΓòæΓûêΓûêΓòæΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòù   ΓòÜΓûêΓûêΓûêΓûêΓûêΓûêΓòùΓûêΓûêΓòæ  ΓûêΓûêΓòæΓûêΓûêΓûêΓûêΓûêΓûêΓûêΓòùΓûêΓûêΓòæ  ΓûêΓûêΓòæ   ΓûêΓûêΓòæ   ΓòÜΓûêΓûêΓûêΓûêΓûêΓûêΓòöΓò¥ΓûêΓûêΓòæ  ΓûêΓûêΓòæ\n ΓòÜΓòÉΓòÉΓòÉΓòÉΓòÉΓò¥ ΓòÜΓòÉΓò¥     ΓòÜΓòÉΓò¥ΓòÜΓòÉΓò¥  ΓòÜΓòÉΓò¥ΓòÜΓòÉΓò¥ΓòÜΓòÉΓòÉΓòÉΓòÉΓòÉΓòÉΓò¥    ΓòÜΓòÉΓòÉΓòÉΓòÉΓòÉΓò¥ΓòÜΓòÉΓò¥  ΓòÜΓòÉΓò¥ΓòÜΓòÉΓòÉΓòÉΓòÉΓòÉΓòÉΓò¥ΓòÜΓòÉΓò¥  ΓòÜΓòÉΓò¥   ΓòÜΓòÉΓò¥    ΓòÜΓòÉΓòÉΓòÉΓòÉΓòÉΓò¥ ΓòÜΓòÉΓò¥  ΓòÜΓòÉΓò¥\n[/]\n\n[]Γ£¿ The Ultimate Gmail Account Creator v Γ£¿[/]\n'''
    features = [
        '≡ƒÜÇ Advanced Anti-Detection System',
        '≡ƒöÆ Phone Verification Bypass',
        '≡ƒîÉ Smart Proxy Integration',
        '≡ƒÄ¿ Beautiful Modern Interface',
        '≡ƒôè Detailed Statistics',
        '≡ƒÆ╛ Auto-Save Accounts',
        '≡ƒöä Auto-Retry on Failure',
        'ΓÜí Lightning Fast Creation']
    feature_text = (lambda .0: if None:
passfor feature in .0:
if f'''[]Γ£ô[/] [][/]''':
passf'''[]Γ£ô[/] [][/]''')(features())
    copyright_info = f'''\n[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]\n[]┬⌐ 2025 Shadow Hacker - All Rights Reserved[/]\n[]≡ƒîÉ Website: https://www.shadowhackr.com[/]\n[]≡ƒôÿ Facebook: www.facebook.com/ShadowHackr[/]\n[]≡ƒô▒ WhatsApp: +962796668987[/]\n[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]\n'''
    None(Panel(f'''\n\n\n''', border_style = CONFIG['theme_color'], padding = (1, 2), title = '[bold]Welcome to Gmail Creator Pro[/]', subtitle = '[bold]By SHADOWHACKER[/]'))


def show_beautiful_menu():
    '''Display a beautiful menu with animations'''
    menu_items = [
        ('1', 'Create Gmail Accounts', '≡ƒÜÇ Start creating new Gmail accounts automatically'),
        ('2', 'View Statistics', '≡ƒôè View detailed creation statistics and success rates'),
        ('3', 'Settings', 'ΓÜÖ∩╕Å Configure proxy, user agents, and other settings'),
        ('4', 'View Saved Accounts', '≡ƒôü View all created accounts and their details'),
        ('5', 'Exit', '≡ƒæï Exit the application')]
    menu_text = (lambda .0: if None:
passfor None in .0:
if (desc,):
passif f'''[].[/] [][/]\n   [][/]''':
pass)(menu_items())
    None(Panel(menu_text, title = '[bold]Menu Options[/]', border_style = CONFIG['theme_color'], padding = (1, 2)))


def show_creation_progress(current, total):
    '''Show beautiful progress bars for account creation'''
    progress = SpinnerColumn()(TextColumn('[progress.description]{task.description}'), None, BarColumn(complete_style = CONFIG['theme_color']), TaskProgressColumn(), console = console)
    overall_task = progress.add_task(f'''[]Overall Progress''', total = total)
    account_task = progress.add_task(f'''[]Current Account''', total = 100)
    if current < total:
        progress.update(overall_task, completed = current)
        for None in ((0, 'Initializing browser...'), (10, 'Opening Gmail signup...'), (20, 'Filling personal info...'), (40, 'Setting up email...'), (60, 'Creating password...'), (80, 'Bypassing verification...'), (90, 'Finalizing account...'), (100, 'Account created successfully!')):
            if ():
                None(0.5)
                continue
                progress.update(account_task, completed = 0)
                if current < total:
                    continue
    None(None, None)
    return None
    if current += 1:
        pass
    with None:
        if current += 1:
            pass
    if not current += 1:
        pass
    ()


def save_account(email, password):
    '''Save account details with encryption'''
    accounts_file = os.path.join(DATA_DIR, 'accounts.json')
    None(DATA_DIR, exist_ok = True)
    accounts = []
    if os.path.exists(accounts_file):
        pass
    if os.path.exists(accounts_file):
        f = open(accounts_file, 'r')
        accounts = None(f)
    None(None, None)
    email({
        'email': password,
        'password': datetime.now,
        'created_at': None().strftime('%Y-%m-%d %H:%M:%S'),
        'status': 'active' })
    f = open(accounts_file, 'w')
    None(accounts, f, indent = 4)
    None(None, None)
    console.print(f'''[]Γ£ô Account saved successfully![/]''')
    return None
    if json.dump:
        pass
    with None:
        if json.dump:
            pass
    if not json.dump:
        pass
    accounts.append
    json.load
    continue
    if None:
        pass
    with None:
        if None:
            pass
    if not None:
        pass
    os.makedirs
    continue
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error saving account: [/]''')
        e = None
        del e
        return None
        e = None
        del e


def view_statistics():
    '''Show beautiful statistics dashboard'''
    accounts_file = os.path.join(DATA_DIR, 'accounts.json')
    f = open(accounts_file, 'r')
    accounts = None(f)
    None(None, None)
    total = None(len)
    active = (lambda .0: if None:
passfor None in .0:
if None:
if not None['status'] == 'active':
continueif 1:
passcontinue)(accounts())
    success_rate = (active / total) * 100 if total > 0 else 0
    stats_table = Table(title = f'''[]Account Creation Statistics[/]''', show_header = True, header_style = 'bold')
    stats_table.add_column('Metric', style = CONFIG['theme_color'])
    stats_table.add_column('Value', justify = 'right', style = CONFIG['success_color'])
    stats_table.add_row('Total Accounts Created', str(total))
    stats_table.add_row('Active Accounts', str(active))
    'Success Rate'(success_rate, f'''.1f%''')
    if accounts:
        pass
    stats_table.add_row('Last Creation', accounts[-1]['created_at'] if accounts else 'N/A')
    None(Panel(stats_table, border_style = CONFIG['theme_color']))
    return None
    if console.print:
        pass
    with None:
        if console.print:
            pass
    if not console.print:
        pass
    stats_table.add_row
    continue
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error loading statistics: [/]''')
        e = None
        del e
        return None
        e = None
        del e

if (lambda element, text, delay_range: for char in text:
element.send_keys(char)random.uniform(None(delay_range))):
    
    def human_typing(element, text, delay_range):
        for char in text:
            element.send_keys(char)
            random.uniform(None(delay_range))


def human_click(driver, element):
    actions = ActionChains(driver)
    random.uniform(None(0.2, 0.5)).click().perform()
    random.uniform(None(0.5, 1.2))


def warm_up_session(driver):
    print('≡ƒöÑ Warming up browsing session...')
    driver.get('https://www.google.com/')
    random.uniform(None(5, 8))
    search_box = driver.find_element(By.NAME, 'q')
    queries = [
        'today weather',
        'sports news',
        'dream interpretation',
        'currency rates',
        'best movies 2025',
        'how to bake bread',
        'tech news 2025']
    query = None(queries)
    search_box.send_keys(query)
    search_box.submit()
    print(f'''≡ƒöì Searched: ''')
    random.uniform(None(6, 10))
    links = driver.find_elements(By.XPATH, '//h3')
    if links:
        pass
    if links:
        None(links).click()
        print('≡ƒîÉ Browsed first result...')
    random.uniform(None(8, 12))
    driver.get('https://www.bbc.com/')
    random.uniform(None(6, 10))
    driver.get('https://www.wikipedia.org/')
    random.uniform(None(6, 10))
    driver.get('https://www.google.com/maps')
    print('≡ƒù║∩╕Å Opened Google Maps...')
    random.uniform(None(5, 8))
    driver.get('https://www.youtube.com/watch?v=dQw4w9WgXcQ')
    print('≡ƒÄ¼ Watching YouTube video...')
    random.uniform(None(15, 25))
    print('Γ£à Session warmed up!')
    return None
    if time.sleep:
        pass
    if Exception:
        e = time.sleep
        print(f'''ΓÜá∩╕Å Error warming session: ''')
        e = None
        del e
        return None
        e = None
        del e


def try_set_gender(driver, gender_values):
    for value in gender_values:
        gender_elem = driver.find_element(By.CSS_SELECTOR, 'select#gender, select[aria-label="Gender"]')
        select = Select(gender_elem)
        select.select_by_value(value)
        if gender_elem.get_attribute('value') == value or gender_elem.get_attribute('value').lower() == value.lower():
            pass
        return True
        driver.execute_script('\n            let genderSelect = document.querySelector(\'select#gender\') || \n                                 document.querySelector(\'select[aria-label="Gender"]\');\n            if (genderSelect) {\n                genderSelect.value = arguments[0];\n                genderSelect.dispatchEvent(new Event(\'change\', { bubbles: true }));\n            }\n        ', value)
        result = driver.execute_script('\n            let genderSelect = document.querySelector(\'select#gender\') || \n                                 document.querySelector(\'select[aria-label="Gender"]\');\n            return genderSelect ? genderSelect.value : null;\n        ')
        if result:
            pass
        if not result:
            continue
        if not result == value and result.lower() == value.lower():
            continue
        return True
    return False
    if None:
        pass
    select.select_by_visible_text(value)
    continue
    if None:
        pass
    continue
    if None:
        pass
    continue


def try_set_month(driver, month_values):
    for value in month_values:
        month_elem = driver.find_element(By.CSS_SELECTOR, 'select#month, select[aria-label="Month"], select[name="month"]')
        select = Select(month_elem)
        select.select_by_value(value)
        if month_elem.get_attribute('value') == value or month_elem.get_attribute('value').lower() == value.lower():
            pass
        return True
        driver.execute_script('\n            function setMonthValue(value) {\n                let monthSelect = document.querySelector(\'select#month\') || \n                                  document.querySelector(\'select[aria-label="Month"]\') ||\n                                  document.querySelector(\'select[name="month"]\');\n                if (monthSelect) {\n                    monthSelect.value = arguments[0];\n                    monthSelect.dispatchEvent(new Event(\'change\', { bubbles: true }));\n                    for (let i = 0; i < monthSelect.options.length; i++) {\n                        if (monthSelect.options[i].value === arguments[0]) {\n                            monthSelect.selectedIndex = i;\n                            break;\n                        }\n                    }\n                    monthSelect.dispatchEvent(new Event(\'input\', { bubbles: true }));\n                    monthSelect.dispatchEvent(new Event(\'change\', { bubbles: true }));\n                }\n            }\n            setMonthValue(arguments[0]);\n        ', value)
        result = driver.execute_script('\n            let monthSelect = document.querySelector(\'select#month\') || \n                                  document.querySelector(\'select[aria-label="Month"]\') ||\n                                  document.querySelector(\'select[name="month"]\');\n            return monthSelect ? monthSelect.value : null;\n        ')
        if result:
            pass
        if not result:
            continue
        if not result == value and result.lower() == value.lower():
            continue
        return True
    return False
    if None:
        pass
    select.select_by_visible_text(value)
    continue
    if None:
        pass
    continue
    if None:
        pass
    continue


def try_click_month_dropdown(driver, month_name):
    month_dropdown = driver.find_element(By.XPATH, '//*[@id="month"]/div/div[1]/div')
    month_dropdown.click()
    None(1)
    options = driver.find_elements(By.XPATH, '//*[@id="month"]/div/div[2]/ul/li')
    for option in options:
        if not month_name.strip().lower() in option.text.strip().lower():
            continue
        option.click()
        time.sleep
        return True
    return False
    if None:
        pass
    if Exception:
        e = None
        e = None
        del e
        return False
        e = None
        del e


def try_click_gender_dropdown(driver, gender_text):
    gender_dropdown = driver.find_element(By.XPATH, '//*[@id="gender"]/div/div[1]/div')
    gender_dropdown.click()
    None(1)
    options = driver.find_elements(By.XPATH, '//*[@id="gender"]/div/div[2]/ul/li')
    for option in options:
        if not gender_text.strip().lower() in option.text.strip().lower():
            continue
        option.click()
        time.sleep
        return True
    return False
    if None:
        pass
    if Exception:
        e = None
        e = None
        del e
        return False
        e = None
        del e


def create_account(driver, wait, progress, task_id, your_username, your_password):
    update_progress_with_animation(progress, task_id, 'Opening Gmail signup', 10)
    max_retries = 3
    success = False
    for attempt in range(max_retries):
        driver.delete_all_cookies()
        driver.execute_script('window.localStorage.clear();')
        driver.execute_script('window.sessionStorage.clear();')
        driver.get('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp')
        EC.presence_of_element_located(None((By.NAME, 'firstName')))
        success = True
        wait.until
    if success:
        pass
    if not success:
        pass
    raise Exception('Failed to load signup page after multiple attempts')
    None(2)
    first_name = generate_realistic_name()
    last_name = generate_realistic_name()
    driver.execute_script('\n            let firstNameField = document.querySelector(\'input[name="firstName"]\');\n            if (firstNameField) {\n                firstNameField.value = arguments[0];\n                firstNameField.dispatchEvent(new Event(\'input\', { bubbles: true }));\n                firstNameField.dispatchEvent(new Event(\'change\', { bubbles: true }));\n            }\n        ', first_name)
    driver.execute_script('\n            let lastNameField = document.querySelector(\'input[name="lastName"]\');\n            if (lastNameField) {\n                lastNameField.value = arguments[0];\n                lastNameField.dispatchEvent(new Event(\'input\', { bubbles: true }));\n                lastNameField.dispatchEvent(new Event(\'change\', { bubbles: true }));\n            }\n        ', last_name)
    None(1.5)
    driver.execute_script("\n            let nextButton = Array.from(document.querySelectorAll('button')).find(button => \n                button.textContent.toLowerCase().includes('next'));\n            if (nextButton) nextButton.click();\n        ")
    None(3)
    if (year,):
        [
            month,
            str(int(month))] = [
            'January',
            'February',
            'March',
            'April',
            'May',
            'June',
            'July',
            'August',
            'September',
            'October',
            'November',
            'December']
        if month.isdigit():
            pass
        if month_selected:
            pass
        if not month_selected:
            pass
        None(2)
        driver.execute_script('\n            // Fill day\n            let dayField = document.querySelector(\'input[name="day"]\');\n            if (dayField) {\n                dayField.value = arguments[0];\n                dayField.dispatchEvent(new Event(\'input\', { bubbles: true }));\n                dayField.dispatchEvent(new Event(\'change\', { bubbles: true }));\n            }\n            // Fill year\n            let yearField = document.querySelector(\'input[name="year"]\');\n            if (yearField) {\n                yearField.value = arguments[1];\n                yearField.dispatchEvent(new Event(\'input\', { bubbles: true }));\n                yearField.dispatchEvent(new Event(\'change\', { bubbles: true }));\n            }\n        ', day, year)
    [
        your_gender,
        '1',
        '2',
        '3',
        'MALE',
        'FEMALE',
        'OTHER',
        '╪░┘â╪▒',
        '╪ú┘å╪½┘ë',
        '╪º╪«╪▒┘ë'] = time.sleep
    gender_texts = [
        'Male',
        'Female',
        'Other',
        '╪░┘â╪▒',
        '╪ú┘å╪½┘ë',
        '╪º╪«╪▒┘ë']
    gender_selected = try_set_gender(driver, gender_values)
    if gender_selected:
        pass
    if not gender_selected:
        for gtext in gender_texts:
            if try_click_gender_dropdown(driver, gtext):
                pass
            if not try_click_gender_dropdown(driver, gtext):
                continue
            try_set_month(driver, month_values)
    time.sleep
    None(1)
    driver.execute_script('\n            function clickNext() {\n                // Try multiple methods to find the next button\n                let nextButton = Array.from(document.querySelectorAll(\'button\')).find(button => \n                    button.textContent.toLowerCase().includes(\'next\')) ||\n                    document.querySelector(\'button[type="submit"]\') ||\n                    document.querySelector(\'button.VfPpkd-LgbsSe\');\n                \n                if (nextButton) {\n                    nextButton.click();\n                    return true;\n                }\n                return false;\n            }\n            return clickNext();\n        ')
    None(2)
    heading_xpaths = [
        "//div[contains(text(), 'Choose your Gmail address')]",
        "//div[contains(text(), 'Create an email address')]",
        "//h1[contains(text(), 'Create an email address')]",
        "//h1[contains(text(), 'Choose your Gmail address')]"]
    heading_found = False
    for hx in heading_xpaths:
        EC.presence_of_element_located(None((By.XPATH, hx)))
        heading_found = True
        wait.until
    time.sleep
    if heading_found:
        pass
    if not heading_found:
        pass
    raise Exception('Email-selection heading not found (UI text may have changed).')
    None(2)
    create_own_option = None
    xpath_selectors = [
        "//div[contains(text(), 'Create your own Gmail address')]",
        "//span[contains(text(), 'Create your own Gmail address')]",
        "//label[contains(text(), 'Create your own Gmail address')]",
        "//div[contains(@class, 'VfPpkd-StrnGf-rymPhb')]//span[contains(text(), 'Create your own')]"]
    for xpath in xpath_selectors:
        elements = driver.find_elements(By.XPATH, xpath)
        for element in elements:
            if element.is_displayed():
                pass
            if not element.is_displayed():
                continue
            create_own_option = element
            time.sleep
    time.sleep
    if create_own_option:
        pass
    if create_own_option:
        pass
    
    if create_own_option:
        pass
    if create_own_option:
        driver.execute_script('arguments[0].scrollIntoView(true);', create_own_option)
        None(1)
        create_own_option.click()
        None(2)
        username_field = None
        field_selectors = [
            "//input[@type='text']",
            "//input[@name='Username']",
            "//input[@jsname='YPqjbf']",
            "//input[contains(@class, 'whsOnd')]",
            "//input[contains(@class, 'VfPpkd-fmcmS-wGMbrd')]"]
        for selector in field_selectors:
            elements = driver.find_elements(By.XPATH, selector)
            for element in elements:
                if element.is_displayed():
                    pass
                if not element.is_displayed():
                    continue
                if element.is_enabled():
                    pass
                if not element.is_enabled():
                    continue
                username_field = element
                time.sleep
        if username_field:
            pass
        if username_field:
            pass
        
        if username_field:
            pass
    return False
    if time.sleep if username_field else time.sleep:
        pass
    if Exception:
        e = time.sleep if username_field else time.sleep
        if attempt == max_retries - 1:
            pass
        raise Exception(f'''Could not load signup page: ''')
    None(2)
    driver.refresh()
    e = None
    del e
    continue
    e = None
    del e
    if wait.until:
        pass
    if Exception:
        wait.until
        continue
    if wait.until:
        pass
    wait.until
    continue
    if wait.until:
        pass
    wait.until
    radio_button = driver.find_element(By.XPATH, "//input[@type='radio' and following-sibling::*[contains(text(), 'Create your own')]]")
    radio_button.click()
    continue
    if time.sleep:
        pass
    time.sleep
    driver.execute_script('arguments[0].click();', create_own_option)
    continue
    if wait.until:
        pass
    wait.until
    continue
    if wait.until:
        pass
    wait.until
    driver.execute_script('arguments[0].value = arguments[1];', username_field, your_username)
    continue
    if None:
        pass
    ActionChains(driver).move_to_element(username_field).click().send_keys(your_username).perform()
    continue
    if wait.until:
        pass
    wait.until
    continue
    if wait.until:
        pass
    wait.until
    driver.execute_script('arguments[0].click();', next_button)
    continue
    if None:
        pass
    ActionChains(driver).move_to_element(next_button).click().perform()
    continue
    if wait.until:
        pass
    wait.until
    continue
    if wait.until:
        pass
    wait.until
    console.print(f'''[]Failed to proceed after password entry[/]''')
    return False
    if wait.until:
        pass
    if Exception:
        e = wait.until
        console.print(f'''[]Error in password entry: [/]''')
        e = None
        del e
        return False
        e = None
        del e
    if wait.until:
        pass
    if Exception:
        e = wait.until
        console.print(f'''[]Error in email selection: [/]''')
        e = None
        del e
        return False
        e = None
        del e
    if wait.until:
        pass
    if Exception:
        e = wait.until
        console.print(f'''[]Error creating account: [/]''')
        e = None
        del e
        return False
        e = None
        del e


def update_progress_with_animation(progress, task_id, message, percentage):
    '''Update progress with smooth animation'''
    current = progress.tasks[task_id].completed
    steps = 10
    step_size = (percentage - current) / steps
    for i in range(steps):
        new_percentage = current + step_size * (i + 1)
        progress.update(task_id, description = f'''[]...[/]''', completed = new_percentage)
        None(0.05)


def click_next_button(driver):
    '''Smart next button detection and click'''
    next_button_selectors = [
        "//span[contains(text(), 'Next')]",
        "//button[contains(@class, 'VfPpkd-LgbsSe')]",
        "//*[contains(text(), 'Next')]"]
    for selector in next_button_selectors:
        buttons = driver.find_elements(By.XPATH, selector)
        for button in buttons:
            if button.is_displayed():
                pass
            if not button.is_displayed():
                continue
            
            
            return None, None, safe_click(driver, button)
    return False
    if None:
        pass
    continue


def smart_find_element(driver, selectors):
    '''Find element using multiple selectors'''
    for None in selectors:
        if ():
            if element:
                pass
            if element:
                if element.is_displayed():
                    pass
                if element.is_displayed():
                    
                return wait_and_find_element(driver, by, value, timeout = 5), element
            continue
            return None
            if ():
                pass
    ()
    continue


def fill_field_smart(driver, field, value):
    '''Fill field using multiple methods'''
    if (lambda : field.send_keys(value)) or (lambda : driver.execute_script('arguments[0].value = arguments[1]', field, value)) or (lambda : ActionChains(driver).move_to_element(field).click().send_keys(value).perform()):
        methods = [
            (lambda : driver.execute_script('arguments[0].value = arguments[1]', field, value)),
            (driver, field, value),
            (lambda : ActionChains(driver).move_to_element(field).click().send_keys(value).perform())]
        for method in methods:
            None()
            method
            return True
        return False
        if (field, value):
            pass
    (field, value)
    continue


def validate_birthday(birthday_str):
    '''Validate and parse birthday string'''
    if (year,):
        pass
    return (month, day, year)
    if '1990':
        pass
    '1990'
    return ('1', '1', '1990')


def generate_realistic_name():
    '''Generate names from external file only - NO fallback'''
    if names_list:
        pass
    if names_list:
        full_name = None(names_list)
        if ' ' in full_name:
            pass
        return full_name
    return None
    print('Error: names.txt is empty or not found! Please add names to names.txt')
    return f''''''


def bypass_phone_verification(driver, wait):
    '''Enhanced phone verification bypass with multiple strategies'''
    console.print(f'''[]Attempting to skip phone verification...[/]''')
    skip_button_selectors = [
        "//button[contains(text(), 'Skip')]",
        "//button[contains(text(), '╪¬╪«╪╖┘è')]",
        "//span[contains(text(), 'Skip')]",
        "//span[contains(text(), '╪¬╪«╪╖┘è')]",
        "//div[contains(text(), 'Skip')]",
        "//div[contains(text(), '╪¬╪«╪╖┘è')]",
        "//button[@aria-label='Skip']",
        "//button[contains(@class, 'VfPpkd-LgbsSe') and contains(text(), 'Skip')]"]
    for selector in skip_button_selectors:
        skip_button = EC.element_to_be_clickable(None((By.XPATH, selector)))
        driver.execute_script('arguments[0].click();', skip_button)
        None(2)
        console.print(f'''[]Γ£ô Skipped phone verification![/]''')
        time.sleep
        return True
    alternative_selectors = [
        "//button[contains(text(), 'Try another way')]",
        "//button[contains(text(), 'Try a different way')]",
        "//span[contains(text(), 'Try another way')]",
        "//div[contains(text(), 'Try another way')]"]
    for selector in alternative_selectors:
        alternative_button = EC.element_to_be_clickable(None((By.XPATH, selector)))
        driver.execute_script('arguments[0].click();', alternative_button)
        None(2)
        skip_options = [
            "//div[contains(text(), 'Skip')]",
            "//button[contains(text(), 'Skip')]",
            "//span[contains(text(), 'Skip')]"]
        for skip_sel in skip_options:
            skip_btn = driver.find_element(By.XPATH, skip_sel)
            if skip_btn.is_displayed():
                pass
            if skip_btn.is_displayed():
                driver.execute_script('arguments[0].click();', skip_btn)
                None(2)
                console.print(f'''[]Γ£ô Skipped via alternative method![/]''')
                time.sleep
                time.sleep
            return True
    close_selectors = [
        "//button[@aria-label='Close']",
        "//button[contains(@class, 'close')]",
        "//button[contains(@aria-label, 'Back')]"]
    for selector in close_selectors:
        close_btn = driver.find_element(By.XPATH, selector)
        if close_btn.is_displayed():
            pass
        if close_btn.is_displayed():
            driver.execute_script('arguments[0].click();', close_btn)
            None(2)
            time.sleep
        return True
    return False
    if None:
        pass
    continue
    if None:
        pass
    continue
    if None:
        pass
    continue
    if None:
        pass
    continue
    if None:
        pass
    continue
    if None:
        pass
    return False
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error in bypass_phone_verification: [/]''')
        e = None
        del e
        return False
        e = None
        del e


def handle_verification_smart(driver, wait, progress):
    '''Smart phone verification handler with skip and 5sim support'''
    update_progress_with_animation(progress, progress.tasks[0].id, 'Handling phone verification', 85)
    console.print(f'''[]Attempting to bypass phone verification...[/]''')
    if bypass_phone_verification(driver, wait):
        pass
    if bypass_phone_verification(driver, wait):
        None(2)
    driver.find_element(By.NAME, 'phoneNumberId')
    console.print(f'''[]Skip failed, trying phone verification with 5sim...[/]''')
    phone_data = get_temp_phone_number()
    if phone_data:
        pass
    if not phone_data:
        console.print(f'''[]Could not get phone number. Account creation may fail.[/]''')
        None(2)
        if bypass_phone_verification(driver, wait):
            pass
        if bypass_phone_verification(driver, wait):
            pass
        return True
    return False
    if isinstance(phone_data, dict):
        pass
    phone_number = phone_data.get('phone') if isinstance(phone_data, dict) else phone_data
    phone_input = EC.presence_of_element_located(None((By.NAME, 'phoneNumberId')))
    phone_input.clear()
    None(0.5)
    human_typing(phone_input, phone_number)
    None(1)
    next_button_selectors = [
        "//button[contains(text(), 'Next')]",
        "//button[@type='submit']",
        "//button[contains(@class, 'VfPpkd-LgbsSe')]"]
    for selector in next_button_selectors:
        next_btn = driver.find_element(By.XPATH, selector)
        if next_btn.is_displayed():
            pass
        if next_btn.is_displayed():
            if next_btn.is_enabled():
                pass
            if next_btn.is_enabled():
                driver.execute_script('arguments[0].click();', next_btn)
                time.sleep
            
    WebDriverWait(driver, 10).until
    None(3)
    code_input = EC.presence_of_element_located(None((By.NAME, 'code')))
    console.print(f'''[]Waiting for verification code from 5sim...[/]''')
    verification_code = get_verification_code_smart(phone_data)
    if verification_code:
        pass
    if not verification_code:
        console.print(f'''[]Could not get verification code. Trying manual skip...[/]''')
        if bypass_phone_verification(driver, wait):
            pass
        if bypass_phone_verification(driver, wait):
            pass
        return True
    return False
    code_input.clear()
    None(0.5)
    human_typing(code_input, verification_code)
    None(1)
    verify_button_selectors = [
        "//button[contains(text(), 'Verify')]",
        "//button[contains(text(), 'Next')]",
        "//button[@type='submit']"]
    for selector in verify_button_selectors:
        verify_btn = driver.find_element(By.XPATH, selector)
        if verify_btn.is_displayed():
            pass
        if verify_btn.is_displayed():
            if verify_btn.is_enabled():
                pass
            if verify_btn.is_enabled():
                driver.execute_script('arguments[0].click();', verify_btn)
                time.sleep
            
    WebDriverWait(driver, 30).until
    None(3)
    console.print(f'''[]Γ£ô Phone verification completed![/]''')
    return True
    if time.sleep:
        pass
    time.sleep
    console.print(f'''[]Γ£ô Successfully bypassed phone verification![/]''')
    return True
    if None:
        pass
    continue
    if None:
        pass
    continue
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error in phone verification: [/]''')
        if bypass_phone_verification(driver, wait):
            pass
        if bypass_phone_verification(driver, wait):
            e = None
            del e
        return True
        e = None
        del e
        return False
        e = None
        del e
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error in handle_verification_smart: [/]''')
        e = None
        del e
        return False
        e = None
        del e


def get_5sim_phone_number():
    '''Get phone number from 5sim API'''
    if FIVESIM_API_KEY:
        pass
    if not FIVESIM_API_KEY:
        console.print(f'''[]5sim API key not configured![/]''')
    return None
    url = f'''https://5sim.net/v1/user/buy/activation///google'''
    headers = {
        'Authorization': f'''Bearer ''',
        'Accept': 'application/json' }
    response = None(url, headers = headers, timeout = 10)
    if response.status_code == 200:
        data = response.json()
        phone_number = data.get('phone')
        order_id = data.get('id')
        if phone_number:
            pass
        if phone_number:
            console.print(f'''[]Γ£ô Got phone number from 5sim: [/]''')
        return {
            'phone': phone_number,
            'order_id': order_id,
            'service': '5sim' }
    return None
    console.print(f'''[]5sim API error:  - [/]''')
    return None
    if requests.get:
        pass
    if Exception:
        e = requests.get
        console.print(f'''[]Error getting 5sim number: [/]''')
        e = None
        del e
        return None
        e = None
        del e

if (lambda order_id, max_wait: if FIVESIM_API_KEY:
passif FIVESIM_API_KEY:
if order_id:
passif not order_id:
passNoneurl = f'''https://5sim.net/v1/user/check/'''headers = {
'Authorization': f'''Bearer ''',
'Accept': 'application/json' }start_time = None()if None() - start_time < max_wait:
response = None(url, headers = headers, timeout = 10)if response.status_code == 200:
data = response.json()sms = data.get('sms')if sms:
passif sms and len(sms) > 0:
latest_sms = sms[0]code_text = latest_sms.get('text', '')import recode_match = None('\\b\\d{6}\\b', code_text)if code_match:
passif code_match:
code = code_match.group()console.print(f'''[]Γ£ô Got verification code: [/]''')codecode_match = None('\\d+', code_text)if code_match:
passif code_match:
code = code_match.group()[:6]console.print(f'''[]Γ£ô Got verification code: [/]''')codeNone(3)if None() - start_time < max_wait:
continueNoneif time.time:
passif Exception:
e = time.timeconsole.print(f'''[]Error getting 5sim code: [/]''')e = Nonedel eNonee = Nonedel e):
    
    def get_5sim_verification_code(order_id, max_wait):
        '''Get verification code from 5sim API'''
        if FIVESIM_API_KEY:
            pass
        if FIVESIM_API_KEY:
            if order_id:
                pass
            if not order_id:
                pass
        return None
        url = f'''https://5sim.net/v1/user/check/'''
        headers = {
            'Authorization': f'''Bearer ''',
            'Accept': 'application/json' }
        start_time = None()
        if None() - start_time < max_wait:
            response = None(url, headers = headers, timeout = 10)
            if response.status_code == 200:
                data = response.json()
                sms = data.get('sms')
                if sms:
                    pass
                if sms and len(sms) > 0:
                    latest_sms = sms[0]
                    code_text = latest_sms.get('text', '')
                    import re
                    code_match = None('\\b\\d{6}\\b', code_text)
                    if code_match:
                        pass
                    if code_match:
                        code = code_match.group()
                        console.print(f'''[]Γ£ô Got verification code: [/]''')
                    return code
                code_match = None('\\d+', code_text)
                if code_match:
                    pass
                if code_match:
                    code = code_match.group()[:6]
                    console.print(f'''[]Γ£ô Got verification code: [/]''')
            return code
        None(3)
        if None() - start_time < max_wait:
            continue
        return None
        if time.time:
            pass
        if Exception:
            e = time.time
            console.print(f'''[]Error getting 5sim code: [/]''')
            e = None
            del e
            return None
            e = None
            del e


def get_temp_phone_number():
    '''Get temporary phone number from multiple services (5sim preferred)'''
    if FIVESIM_API_KEY:
        pass
    if FIVESIM_API_KEY:
        phone_data = get_5sim_phone_number()
        if phone_data:
            pass
        if phone_data:
            pass
    return phone_data
    console.print(f'''[]No phone service available. Please configure 5sim API key.[/]''')

if (lambda phone_data: if phone_data:
passif phone_data and phone_data.get('service') == '5sim':
passget_5sim_verification_code(phone_data.get('order_id'))max_retries = 5for attempt in range(max_retries):
None(5)Noneif None:
passNone(2)continue):
    
    def get_verification_code_smart(phone_data):
        '''Get verification code with smart retry'''
        if phone_data:
            pass
        if phone_data and phone_data.get('service') == '5sim':
            pass
        return get_5sim_verification_code(phone_data.get('order_id'))
        max_retries = 5
        for attempt in range(max_retries):
            None(5)
        return None
        if None:
            pass
        None(2)
        continue


def generate_temp_email():
    '''Generate temporary email from multiple services'''
    services = [
        'temp-mail.org',
        '10minutemail.com',
        'guerrillamail.com']
    username = random.choices(None(string.ascii_lowercase + string.digits, k = 10))
    domain = None(services)
    return f'''@'''

if (lambda driver, element, retries: for attempt in range(retries):
driver.execute_script('arguments[0].click();', element)TrueFalseif None:
passActionChains(driver).move_to_element(element).click().perform()Trueif None:
passelement.click()Trueif None:
passdriver.execute_script("\n                            var event = new MouseEvent('click', {\n                                'view': window,\n                                'bubbles': true,\n                                'cancelable': true\n                            });\n                            arguments[0].dispatchEvent(event);\n                        ", element)Trueif None:
passif attempt == retries - 1:
passFalseNone(1)continue):
    
    def safe_click(driver, element, retries):
        '''Enhanced safe click with multiple methods'''
        for attempt in range(retries):
            driver.execute_script('arguments[0].click();', element)
            return True
        return False
        if None:
            pass
        ActionChains(driver).move_to_element(element).click().perform()
        return True
        if None:
            pass
        element.click()
        return True
        if None:
            pass
        driver.execute_script("\n                            var event = new MouseEvent('click', {\n                                'view': window,\n                                'bubbles': true,\n                                'cancelable': true\n                            });\n                            arguments[0].dispatchEvent(event);\n                        ", element)
        return True
        if None:
            pass
        if attempt == retries - 1:
            pass
        return False
        None(1)
        continue


def create_driver():
    '''Create and configure Chrome driver with optimal settings'''
    chrome_options = ChromeOptions()
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--disable-infobars')
    chrome_options.add_argument('--disable-notifications')
    chrome_options.add_argument('--disable-software-rasterizer')
    chrome_options.add_argument('--disable-webgl')
    chrome_options.add_argument('--disable-webgl2')
    chrome_options.add_argument('--disable-logging')
    chrome_options.add_argument('--log-level=3')
    chrome_options.add_argument('--ignore-certificate-errors')
    chrome_options.add_argument('--ignore-ssl-errors')
    chrome_options.add_argument('--no-experiments')
    chrome_options.add_argument('--no-default-browser-check')
    chrome_options.add_argument('--no-first-run')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    'user-agent='(f'''''')
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--disable-popup-blocking')
    service = ChromeService()
    max_retries = 3
    for attempt in range(max_retries):
        driver = None(service = service, options = chrome_options)
        driver.maximize_window()
        driver.set_page_load_timeout(30)
        driver.execute_script("\n                    Object.defineProperty(navigator, 'webdriver', {get: () => undefined});\n                    Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]});\n                    Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']});\n                    Object.defineProperty(navigator, 'platform', {get: () => 'Win32'});\n                ")
        driver.get('https://www.google.com')
        None(2)
        
        return time.sleep, driver
    chrome_options.add_argument
    return None
    if None:
        pass
    if Exception:
        if attempt == max_retries - 1:
            pass
        raise Exception(f'''Failed to create browser after  attempts: ''')
    None(2)
    if 'driver' in locals():
        time.sleep.quit()
        None = None
        del e
        continue
    e = None
    del e
    continue
    if None:
        pass
    e = None
    del e
    continue
    e = None
    del e
    if None:
        pass
    if Exception:
        e = None
        console.print(f'''[]Error creating driver: [/]''')
        e = None
        del e
        return None
        e = None
        del e


def main():
    '''Main application loop with beautiful UI'''
    None('cls' if os.name == 'nt' else 'clear')
    show_beautiful_banner()
    show_beautiful_menu()
    choice = None(f'''[]Select an option[/]''', choices = [
        '1',
        '2',
        '3',
        '4',
        '5'], default = '1')
    if choice == '1':
        num_accounts = Prompt.ask(None(f'''[]How many accounts do you want to create?[/]''', default = '1'))
        None(Panel(f'''[]Starting creation of  accounts...[/]\n[]Press Ctrl+C to stop the process[/]''', border_style = CONFIG['theme_color']))
        progress = SpinnerColumn()(TextColumn('[progress.description]{task.description}'), None, BarColumn(complete_style = CONFIG['theme_color']), TaskProgressColumn(), console = console)
        overall_task = progress.add_task(f'''[]Overall Progress''', total = num_accounts)
        account_task = progress.add_task(f'''[]Current Account''', total = 100)
        for i in range(num_accounts):
            driver = create_driver()
            if driver:
                pass
            if not driver:
                pass
            raise Exception('Failed to create browser')
            wait = WebDriverWait(driver, 10)
            name = generate_realistic_name()
            name_parts = name.split()
            username = f''''''
            success = create_account(driver, wait, progress, account_task, username, your_password)
            if success:
                pass
            driver.quit()
            progress.update(overall_task, advance = 1)
            progress.update(account_task, completed = 0)
        None(None, None)
    elif choice == '2':
        view_statistics()
    elif choice == '3':
        pass
    elif choice == '4':
        pass
    else:
        console.print(f'''[]Thanks for using Gmail Creator Pro! Goodbye! ≡ƒæï[/]''')
        return None
    input(f'''\n[]Press Enter to continue...[/]''')
    continue
    if None if len(name_parts) >= 2 else None if success else first_name:
        pass
    None if len(name_parts) >= 2 else None if success else first_name
    continue
    if console.print:
        pass
    if Exception:
        e = console.print
        console.print(f'''[]Error in account creation cycle: [/]''')
        Progress.quit()
        e = None
        del e
        continue
        if None:
            pass
        e = None
        del e
        continue
        e = None
        del e
    if None:
        pass
    with None:
        if None:
            pass
    if not None:
        pass
    int
    console.print
    continue
    if Prompt.ask:
        pass
    if KeyboardInterrupt:
        Prompt.ask
        console.print(f'''\n[]Process interrupted by user.[/]''')
        console.print(f'''\n[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]''')
        console.print(f'''[]┬⌐ 2025 Shadow Hacker - All Rights Reserved[/]''')
        console.print(f'''[]≡ƒîÉ Website: https://www.shadowhackr.com[/]''')
        console.print(f'''[]≡ƒôÿ Facebook: www.facebook.com/ShadowHackr[/]''')
        console.print(f'''[]≡ƒô▒ WhatsApp: +962796668987[/]''')
        console.print(f'''[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]\n''')
        int.quit()
        return None
        if None:
            pass
        return None
    if Exception:
        e = None
        console.print(f'''\n[]An error occurred: [/]''')
        console.print(f'''\n[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]''')
        console.print(f'''[]┬⌐ 2025 Shadow Hacker - All Rights Reserved[/]''')
        console.print(f'''[]≡ƒîÉ Website: https://www.shadowhackr.com[/]''')
        console.print(f'''[]≡ƒôÿ Facebook: www.facebook.com/ShadowHackr[/]''')
        console.print(f'''[]≡ƒô▒ WhatsApp: +962796668987[/]''')
        console.print(f'''[]ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöü[/]\n''')
        Prompt.ask.quit()
        e = None
        del e
        return None
        if os.system:
            pass
        os.system
        e = None
        del e
        return None
        e = None
        del e

if __name__ == '__main__':
    None()
return None
return None
if main:
    pass
if ImportError:
    main
    YOUR_BIRTHDAY = '2 4 1950'
    YOUR_GENDER = '1'
    YOUR_PASSWORD = ''
    FIVESIM_API_KEY = ''
    FIVESIM_COUNTRY = 'usa'
    FIVESIM_OPERATOR = 'any'
    USE_ARABIC_NAMES = True
    NAMES_FILE = os.path.join(DATA_DIR, 'names.txt')
    continue
    if (120,):
        pass
with None:
    if (120,):
        pass
if not (120,):
    pass
(3,)
(None,)
(120,)
continue
if load_names_from_file:
    pass
if FileNotFoundError:
    load_names_from_file
    None('Error: config/password.txt file not found! Please create it.')
    your_password = ''
    continue
    if Console:
        pass
with None:
    if Console:
        pass
if not Console:
    pass
print
((0.1, 0.3),)
Console
continue
if open:
    pass
if FileNotFoundError:
    open
    FIVESIM_API_KEY = ''
    continue
