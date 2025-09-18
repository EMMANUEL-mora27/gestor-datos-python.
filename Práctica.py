# -*- coding: utf-8 -*-
"""
Created on Mon Sep 15 14:13:26 2025

@author: Emmanuel
"""

def show_menu():
    print('Welcome, what would you like to do today?')
    print('1. Add new user: ')
    print('2. Search user: ')
    print('3. List: ')
    print('4. Erase: ')
    print('5. Exit: ')



def add_record(records):
    name = input('Enter name: ')
    age = input('Enter age: ')
    date = input('Enter date (dd/mm/yyyy): ')
    id_number = input('Enter ID: ')
    records.append({'name': name, 'age': age, 'date': date, 'id': id_number})
    print('-----------------------')
    print('Your information has been added.')
    print('-----------------------')
    
def search_record(records):
    id_number = input('Enter ID to search: ')
    found = [r for r in records if r['id'] == id_number]
    if found:
        for r in found:
            print('-----------------------')
            print(f'Name: {r["name"]}, Age: {r["age"]}, Date: {r["date"]}, ID: {r["id"]}')
            print('-----------------------')
    else:
        print('-----------------------')
        print('No information found with that ID.')
        print('-----------------------')

def list_records(records):
    if records:
        for r in records:
            print('-----------------------')
            print(f'Name: {r["name"]}, Age: {r["age"]}, Date: {r["date"]}, ID: {r["id"]}')
            print('-----------------------')
    else:
        print('-----------------------')
        print('No information stored.')
        print('-----------------------')

def delete_record(records):
    id_number = input('Enter ID to delete: ')
    filtered = [r for r in records if r["id"] != id_number]
    if len(filtered) == len(records):
        print('-----------------------')
        print("No information found with that ID to delete.")
        print('-----------------------')
    else:
        records[:] = filtered
        print('-----------------------')
        print('The information has been deleted.')
        print('-----------------------')

def main():
    records = []
    while True:
        show_menu()
        option = input('Select an option (1-5): ')
        if option == "1":
            add_record(records)
        elif option == "2":
            search_record(records)
        elif option == "3":
            list_records(records)
        elif option == "4":
            delete_record(records)
        elif option == "5":
            print('Exiting program. Au revoir')
            break
        else:
            print('Invalid option, please try again.')

if __name__ == "__main__":
    main()
    
