# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 22:14:00 2026

@author: MEPI
"""
from Collection import CollectionRecord
import json
def save(records, filename):
    data={}
    for rec in records.values():
        data[rec.ID]={"id":rec.ID,"group name":rec.group_name,"weight":rec.weight,"week":rec.week}
    with open(filename,"w") as file:
        json.dump(data,file)    
def load(filename):
    with open(filename, "r") as file:
        data=json.load(file)
    records={}    
    for rec in data.values():
            records[rec["id"]]=collectionRecord(rec["id"],rec["group name"],rec["weight"],rec["week"])
    return records
