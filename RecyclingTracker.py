
# -*- coding: utf-8 -*-

import Feature1
from feature4 import compare_weeks
import saveLoad

class RecyclingTracker:
    def __init__(self):
        self.records={}

    def add_record(self,ID, group_name,material_type,weight,week):
        return Feature1.add_record(self.records,ID,group_name,material_type,weight,week)

    def edit_record(self,ID,group_name,material_type,weight,week):
        return Feature1.edit_record(self.records,ID,group_name,material_type,weight,week)

    def delete_record(self,ID):
        return Feature1.delete_record(self.records,ID)

    def search_record(self,ID):
        return Feature1.search_record(self.records,ID)

    def compare_records(self,week1,week2):
        return compare_weeks(self.records,week1,week2)

    def save(self,filename,targets):
        saveLoad.save(self.records,filename,targets)

    def load(self,filename):
        records, targets = saveLoad.load(filename)
        self.records = records
        return targets
