
# -*- coding: utf-8 -*-

from Feature1 import add_record, weight_valid
import json


def save(records, filename, targets):
    data={}

    for rec in records.values():
        data[rec.ID]={"id":rec.ID,
                      "group name":rec.group_name,
                      "material type":rec.material_type,
                      "weight":rec.weight,
                      "week":rec.week}

    with open(filename,"w") as file:
        json.dump({"records":data,"targets":targets},file)


def load(filename):
    with open(filename, "r") as file:
        data=json.load(file)

    # check the saved data before replacing the current records
    if type(data) != dict or type(data.get("records")) != dict or type(data.get("targets")) != dict:
        raise ValueError("Invalid save file format.")

    records={}

    for ID, rec in data["records"].items():

        if type(rec) != dict or ID != rec.get("id"):
            raise ValueError("Invalid collection record.")

        if not add_record(records,rec["id"],rec["group name"],
                          rec["material type"],rec["weight"],rec["week"]):
            raise ValueError("Invalid collection record.")

    targets={}

    for group, target in data["targets"].items():

        if not group.strip() or not weight_valid(target):
            raise ValueError("Invalid saved target.")

        targets[group]=target

    return records, targets
