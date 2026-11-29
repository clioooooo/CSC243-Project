# -*- coding: utf-8 -*-
from Collection import CollectionRecord
def make_int(week):
    return week//1
def week_valid(week):
    if 0<week<53:
        return True
    return False
def weight_valid(weight):
    if weight>0:
        return True
    return False
def add_record(records,ID, group_name ,material_type,weight,week):
    if not week_valid(make_int(week)) or not weight_valid(weight):
        return False
    else:
        records[ID]=CollectionRecord(ID,group_name,material_type,weight,make_int(week))
        return True
def edit_record(records,ID, group_name, material_type,weight,week):
    if ID not in records or not week_valid(make_int(week)) or not weight_valid(weight) :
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

