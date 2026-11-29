# -*- coding: utf-8 -*-

def compare_weeks(records,week1,week2):
    
    week1_groups={}
     
    week2_groups={}
    
    difference={}
    
    group_names=[]
    
    for rec in records.values():
        
        if rec.group_name not in group_names:
            group_names.append(rec.group_name)
            
    for i in range(len(group_names)) : 
        
            for rec in records.values():
                
                if rec.group_name==group_names[i] and rec.week<=week1:
                    
                    if rec.group_name not in week1_groups:
                        week1_groups[rec.group_name]=1 
                    else:
                        week1_groups[rec.group_name]+=1
                        
    for i in range(len(group_names)) : 
        
        for rec in records.values():
            
               if rec.group_name==group_names[i] and rec.week<=week2 :
                   
                   if rec.group_name not in week2_groups:
                       
                        week2_groups[rec.group_name]=1 
                       
                   else:
                       
                        week2_groups[rec.group_name]+=1
    overall_difference=0
    for name in group_names:
        
        if name not in week1_groups:
               week1_groups[name]=0
            
        if name not in week2_groups:
            week2_groups[name]=0
            
        difference[name]=week2_groups[name]-week1_groups[name]
        
    overall_difference=sum(difference.values())
    
    return week1_groups,week2_groups,difference, overall_difference
