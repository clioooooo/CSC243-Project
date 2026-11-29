
# -*- coding: utf-8 -*-
from Collection import CollectionRecord

def make_int(week):
    return int(week)

def week_valid(week):
    if type(week) == int and 1 <= week <= 52:
        return True
    return False

def weight_valid(weight):
    if type(weight) in (int, float) and 0 < weight < float("inf"):
        return True
    return False

def text_valid(ID, group_name, material_type):
    for text in (ID, group_name, material_type):
        if type(text) != str or not text.strip():
            return False
    return True

def add_record(records,ID, group_name ,material_type,weight,week):
    if not text_valid(ID, group_name, material_type) or ID in records or not week_valid(week) or not weight_valid(weight):
        return False
    else:
        records[ID]=CollectionRecord(ID,group_name,material_type,weight,make_int(week))
        return True

def edit_record(records,ID, group_name, material_type,weight,week):
    if not text_valid(ID, group_name, material_type) or ID not in records or not week_valid(week) or not weight_valid(weight):
        return False
    else:
        records[ID].change(group_name,material_type,weight,make_int(week))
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
