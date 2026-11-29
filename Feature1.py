# -*- coding: utf-8 -*-
"""
Created on Sat Nov 21 20:52:24 2026

@author: MEPI
"""

from Collection import CollectionRecord
def week_valid(week):
    if 0<week<53:
        return True
    else:
        return False
def add_record(records,ID, group_name ,material_type,weight,week):
    if not week_valid(week):
        return False
    else:
        records[ID]=CollectionRecord(ID,group_name,material_type,weight,week)
        return True
def edit_record(records,ID, group_name, material_type,weight,week):
    if ID not in records:
        return False
    if not week_valid(week):
        return False
    else:
        records[ID].change(group_name,material_type,weight,week) 
        return True
def delete_record(records,ID):
    if ID not in records:
        return False
    else:
        del records[ID]
        return True
def search_record(records, ID):
    if ID not in records:
        return False
    else:
        return records[ID]
