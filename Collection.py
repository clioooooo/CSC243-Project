# -*- coding: utf-8 -*-

class CollectionRecord:
    def __init__(self, ID, group_name, material_type, positive_weight, week):
        self.ID=ID
        self.group_name=group_name
        self.material_type=material_type
        self.weight=positive_weight
        self.week=week
    def change(self, group_name, material_type, positive_weight, week):
        self.group_name=group_name
        self.material_type=material_type
        self.weight=positive_weight
        self.week=week
     
