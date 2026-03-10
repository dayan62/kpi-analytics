#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import os
import re
import glob


# In[2]:


total_uuall = pd.read_csv('‪file1')
print(total_uuall)
uu_4gsms = 'folderinput'
output = 'folderoutput'


# In[3]:


df=pd.DataFrame(columns=['EVENT_START_DATE','CIRCLE_CODE','VALUE','CAT','KPI'])
df1=pd.DataFrame()
values=pd.DataFrame()
values2=pd.DataFrame()
values3=pd.DataFrame()
values4=pd.DataFrame()

# In[4]:


#total_uuall['EVENT_START_DATE']=total_uuall['EVENT_START_DATE'].astype('datetime64[ns]')


# In[5]:


values3=total_uuall.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['SUBS_CNT'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)
values4=total_uuall.groupby(['EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['SUBS_CNT'].sum()
values4=pd.concat([values4,values4.groupby(['EVENT_START_DATE'],as_index =False)['SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=(values3['SUBS_CNT']/1000000).round(5)
df1 = df1.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df1["CAT"] = values3["BRAND"]
df2=df1.copy()
df2=df2[0:0]
df2['VALUE']=(values4['SUBS_CNT']/1000000).round(5)
df2 = df2.assign(CIRCLE_CODE=values4['CIRCLE_CODE'], EVENT_START_DATE=values4['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Daily Unique Users -ALL (Mn)')


# In[6]:


glued_data = pd.DataFrame()
for file_name in glob.glob(uu_4gsms+'*.csv'):
    x = pd.read_csv(file_name, low_memory=False)
    glued_data = pd.concat([glued_data,x],axis=0,ignore_index=True)
    print(glued_data)


# In[7]:


glued_data['UU_4G']=glued_data['UU_4G']/1000000


# In[8]:


glued_data = glued_data.merge(total_uuall[['SUBS_CIRCLE_ID', 'CIRCLE_CODE']], on='SUBS_CIRCLE_ID', how='inner')
glued_data.drop(columns='SUBS_CIRCLE_ID',inplace=True)


# In[9]:


glued_data=glued_data.drop_duplicates()
glued_data=pd.concat([glued_data,glued_data.groupby(['EVENT_START_DATE'],as_index =False)['UU_4G'].sum(numeric_only=True)],ignore_index=True)
glued_data['KPI']='4G UU including Data and Volte( Mou & SMS) (Mn)'
glued_data['CAT']='Vi'


# In[10]:


glued_data=glued_data.iloc[:,[1,2,0,4,3]]


# In[11]:


glued_data.rename(columns={'UU_4G':'VALUE'},inplace=True)


# In[12]:


df=df._append([glued_data],ignore_index=True)


# In[14]:


df['CIRCLE_CODE'].fillna('Total',inplace=True)
quad={'MH':1,'GJ':1,'MU':1,'DL':1,'WB':1,'KO':1,'UW':1,'UE':1,'KL':1,'MP':1,'PB':2,'HR':2,'AP':3,'KK':3,'RJ':3,'TN':3
      ,'CHN':3,'AS':4,'NE':4,'OR':4,'BH':4,'JK':4,'HP':4,'Total':'Total'}
df['QUAD']=df['CIRCLE_CODE'].map(quad)
df=df.iloc[:,[3,4,0,5,1,2]]
df.sort_values(by=['KPI','EVENT_START_DATE','CAT'], ascending=False,inplace=True)


# In[15]:


df.to_csv(output + 'Final2.csv')


# In[ ]:




