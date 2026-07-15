# -*- coding: utf-8 -*-
"""
Created on Thu May  8 17:32:10 2025

@author: eldi2701
"""
import pandas as pd
from selenium.webdriver.common.by import By
import time
from seleniumbase import Driver
from tqdm import tqdm

url = 'https://openlinkprofiler.org/login'
websites_to_check = ['linkedIn.com', 'facebook.com', 'xmap.ai']
email = 'islameldifrawi@gmail.com'
password = 'Mi@Dim7T123'
backlinks_num_lst, broken_backlinks_num_lst, domain_rank_lst, referring_domains_num_lst, referring_pages_num_lst, crawled_pages_num_lst = [],[],[],[],[],[]

# the login and human check
driver = Driver(uc=True)
driver.uc_open_with_reconnect(url, 4)
#driver.uc_gui_click_captcha()
time.sleep(2)
email_box = driver.find_element(By.XPATH, '//*[@id="email"]')
email_box.send_keys(email) 
time.sleep(0.5)
password_box = driver.find_element(By.XPATH, '//*[@id="password"]')
password_box.click()
password_box.send_keys(password)
password_box.click()
driver.find_element(By.XPATH, '//*[@id="login-btn"]').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="userZiztaPopUp"]/div/div/div[1]/button').click()

def convert_to_num(input:str) -> float():
    return float(input.replace('G','000000000').replace('M','000000').replace('K','000'))

for link in tqdm(websites_to_check):
    domain_text_space = driver.find_element(By.XPATH, '//*[@id="domain"]')
    domain_text_space.clear()
    search = driver.find_element(By.XPATH, '//*[@id="domainForm"]/span')
    time.sleep(2)
    domain_text_space.send_keys(link)
    time.sleep(1)
    search.click()
    #driver.uc_gui_click_captcha()
    time.sleep(3)
    driver.find_element(By.XPATH, '//*[@id="userZiztaPopUp"]/div/div/div[1]/button').click()
    time.sleep(1)
    backlinks_num = convert_to_num(driver.find_element(By.XPATH,
                                        '//*[@id="app"]/div[3]/div[1]/div/div/div[1]/div/div[2]/div/h6').text)
    broken_backlinks_num = convert_to_num(driver.find_element(By.XPATH,
                                               '//*[@id="app"]/div[3]/div[1]/div/div/div[2]/div/div[2]/div/h6').text)
    referring_domains_num = convert_to_num(driver.find_element(By.XPATH,
                                                '//*[@id="app"]/div[3]/div[1]/div/div/div[3]/div/div[2]/div/h6').text)
    referring_pages_num = convert_to_num(driver.find_element(By.XPATH,
                                              '//*[@id="app"]/div[3]/div[1]/div/div/div[4]/div/div[2]/div/h6').text)
    crawled_pages_num = convert_to_num(driver.find_element(By.XPATH,
                                            '//*[@id="app"]/div[3]/div[1]/div/div/div[6]/div/div[2]/div/h6').text)
    domain_rank = driver.find_element(By.XPATH,
                                      '//*[@id="app"]/div[3]/div[1]/div/div/div[5]/div/div[2]/div/h6').text
    
    backlinks_num_lst.append(backlinks_num)
    broken_backlinks_num_lst.append(broken_backlinks_num)
    domain_rank_lst.append(domain_rank)
    referring_domains_num_lst.append(referring_domains_num)
    referring_pages_num_lst.append(referring_pages_num)
    crawled_pages_num_lst.append(crawled_pages_num)
    
    time.sleep(1)
driver.quit()

df = pd.DataFrame()
df['links_domain'] = websites_to_check
df['backlinks_num'] = backlinks_num_lst
df['broken_backlinks_num'] = broken_backlinks_num_lst
df['referring_domains_num'] = referring_domains_num_lst
df['referring_pages_num'] = referring_pages_num_lst
df['crawled_pages_num'] = crawled_pages_num_lst
df['domain_rank'] = domain_rank_lst

df.to_excel('web_domain_traffic.xlsx', index=False)


