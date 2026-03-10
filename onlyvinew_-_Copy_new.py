#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np



# In[2]:


df_inroam=pd.read_csv('file1')
df1_outroam=pd.read_csv('file2')

df2_offnet=pd.read_csv('file3')
df3_onnet=pd.read_csv('file4')
#df4_dailyuuall=pd.read_csv('C:/Users/TEMP/Desktop/office files/BI_Dash_CTOI/MAnual-data/Daily Unique Users -ALL (Mn).csv')
#df_4G_UU=pd.read_csv('C:/Users/TEMP/Desktop/office files/BI_Dash_CTOI/MAnual-data/4G UU including Data and Volte( Mou & SMS) (Mn).csv')


# In[4]:


df1_outroam['EVENT_START_DATE']=df1_outroam['EVENT_START_DATE'].astype('datetime64[ns]')
df1_outroam['REPORTED_DATE']=df1_outroam['REPORTED_DATE'].astype('datetime64[ns]')
df_inroam['EVENT_START_DATE']=df_inroam['EVENT_START_DATE'].astype('datetime64[ns]')
df_inroam['REPORTED_DATE']=df_inroam['REPORTED_DATE'].astype('datetime64[ns]')
df2_offnet['EVENT_START_DATE']=df2_offnet['EVENT_START_DATE'].astype('datetime64[ns]')
df3_onnet['EVENT_START_DATE']=df3_onnet['EVENT_START_DATE'].astype('datetime64[ns]')
df1_outroam['D_4G_UU_SUBS_CNT']=df1_outroam['D_4G_UU_SUBS_CNT']/1000000


# In[5]:


df=pd.DataFrame(columns=['EVENT_START_DATE','CIRCLE_CODE','VALUE','CAT','KPI'])
df1=pd.DataFrame()
df2=pd.DataFrame()
values=pd.DataFrame()
values2=pd.DataFrame()
values3=pd.DataFrame()
values4=pd.DataFrame()


# In[7]:


# Total MOU Daily (Mn)

#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
#vi
values3=df1_outroam.groupby(['EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values3=pd.concat([values3,values3.groupby(['EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['TOTAL_VOICE']/1000000).round(6)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
#values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2,df1],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Total MOU Daily (Mn)')

# In[8]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[9]:


#'% VoLTE MOU'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_ALL_CDR'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)

values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_ALL_CDR'].sum()
values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()
values4.drop(values4[values4['BRAND'] == 'VODA'].index,inplace=True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=(values['TOTAL_VOICE_VOLTE_ALL_CDR']/values2['TOTAL_MOU_USAGE_ALL_CDR']*100).round(6).astype(str) + '%'
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOLTE_ALL_CDR']/values4['TOTAL_MOU_USAGE_ALL_CDR']*100).round(6).astype(str) + '%'
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'

df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('% VoLTE MOU ')

# In[10]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[11]:


#' Min Daily'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['VOICE_CS'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['VOICE_CS'].sum(numeric_only=True)],ignore_index=True)

values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['VOICE_CS'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['VOICE_CS'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=(values['VOICE_CS']/values2['TOTAL_VOICE']*100).round(6)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['VOICE_CS']/values4['TOTAL_VOICE']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2.dropna(subset=['VALUE'],inplace=True)
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily')


# In[12]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[13]:


#'%CS Min Daily HOME'
#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['VOICE_CS'].sum()
values3.drop(values3[values3['USAGE_TYPE'] == 'ROAM_USAGE'].index, inplace = True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['VOICE_CS'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['USAGE_TYPE'] == 'ROAM_USAGE'].index, inplace = True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

df2['VALUE']=(values3['VOICE_CS']/values4['TOTAL_VOICE']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily HOME')


# In[14]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[15]:


#'%CS Min Daily IC'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_IC_VOLTE_DAILY'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_IC_VOLTE_DAILY'].sum(numeric_only=True)],ignore_index=True)

values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_IC'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_IC'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_IC_VOLTE_DAILY'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_IC_VOLTE_DAILY'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_IC'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_IC'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=((values2['TOTAL_VOICE_IC']-values['TOTAL_VOICE_IC_VOLTE_DAILY'])/values2['TOTAL_VOICE_IC']*100).round(6)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=((values4['TOTAL_VOICE_IC']-values3['TOTAL_VOICE_IC_VOLTE_DAILY'])/values4['TOTAL_VOICE_IC']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2.dropna(subset=['VALUE'],inplace=True)
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily IC')

# In[16]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[17]:


#'%CS Min Daily INROAM'
#Vi
values3=df_inroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['VOICE_CS'].sum()
values3.drop(values3[values3['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
values4=df_inroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
df2['VALUE']=(values3['VOICE_CS']/values4['TOTAL_VOICE']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily INROAM')


# In[18]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[19]:


#'%CS Min Daily OG'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_OG_VOLTE_DAILY'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_OG_VOLTE_DAILY'].sum(numeric_only=True)],ignore_index=True)

values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_OG'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_OG'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_OG_VOLTE_DAILY'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_OG_VOLTE_DAILY'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_OG'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_OG'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=((values2['TOTAL_VOICE_OG']-values['TOTAL_VOICE_OG_VOLTE_DAILY'])/values2['TOTAL_VOICE_OG']*100).round(6)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=((values4['TOTAL_VOICE_OG']-values3['TOTAL_VOICE_OG_VOLTE_DAILY'])/values4['TOTAL_VOICE_OG']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2.dropna(subset=['VALUE'],inplace=True)
print(df2)
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily OG')


# In[20]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[21]:


#'%CS Min Daily ROAM'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['VOICE_CS'].sum()
values3.drop(values3[values3['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['VOICE_CS'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

df2['VALUE']=((values3['VOICE_CS']/values4['TOTAL_VOICE'])*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%CS Min Daily ROAM')


# In[22]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[23]:


#'HOMEUSAGE_T'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
values3.drop(values3[values3['USAGE_TYPE'] == 'ROAM_USAGE'].index, inplace = True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['BRAND'] == 'VODA'].index,inplace=True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
values3.reset_index(inplace=True,drop=True)
values4.reset_index(inplace=True,drop=True)
df2['VALUE']=((values3['TOTAL_VOICE']/values4['TOTAL_VOICE'])*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
#df2=pd.concat([df2,df2.groupby(['EVENT_START_DATE'],as_index =False)['VALUE'].sum(numeric_only=True)],ignore_index=True)
df2["CAT"]='Vi'
df2
df=df._append(df2,ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%HOMEUSAGE_T')


# In[24]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[25]:


#'%INROAMUSAGE_T'
#Vi
values3=df_inroam.groupby(['EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
df1=values3[(values3['CIRCLE_CODE'] == 'JK') & (values3['USAGE_TYPE'] == 'INROAM_USA')]
values3.drop(values3[values3['CIRCLE_CODE'] == 'JK'].index, inplace = True)
values3.drop(values3[values3['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
values3.drop(['USAGE_TYPE'],axis=1,inplace=True)
values4=df_inroam.groupby(['EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
df10=values4[values4['CIRCLE_CODE'] == 'JK']
values4.drop(values4[values4['CIRCLE_CODE'] == 'JK'].index, inplace = True)
values5=pd.merge(df1,df10,on='EVENT_START_DATE')
df2['VALUE']=(values5['TOTAL_VOICE_x']/values5['TOTAL_VOICE_y']*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values5['CIRCLE_CODE_x'], EVENT_START_DATE=values5['EVENT_START_DATE'],CAT='Vi')
df1=df1[0:0]
values3.reset_index(inplace=True,drop=True)
values4.reset_index(inplace=True,drop=True)
df1['VALUE']=((values3['TOTAL_VOICE']/values4['TOTAL_VOICE'])*100).round(6)
df1.drop(columns=['USAGE_TYPE','TOTAL_VOICE'],inplace=True)
df1 = df1.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df1["CAT"]='Vi'
df=df._append([df2,df1],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%INROAMUSAGE_T')


# In[26]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[27]:


#'%OUTROAMUSAGE_T'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE','USAGE_TYPE'],as_index =False)['TOTAL_VOICE'].sum()
values3.drop(values3[values3['USAGE_TYPE'] == 'HOME_USAGE'].index, inplace = True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['BRAND'] == 'VODA'].index,inplace=True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)
values3.reset_index(inplace=True,drop=True)
values4.reset_index(inplace=True,drop=True)
df2['VALUE']=((values3['TOTAL_VOICE']/values4['TOTAL_VOICE'])*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
#df2=pd.concat([df2,df2.groupby(['EVENT_START_DATE'],as_index =False)['VALUE'].sum(numeric_only=True)],ignore_index=True)
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%OUTROAMUSAGE_T')


# In[28]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[29]:


#'%i Min Daily'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values2.drop(values2[values2['BRAND'] == 'VODA'].index,inplace=True)
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE'].sum()
values4.drop(values4[values4['BRAND'] == 'VODA'].index,inplace=True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE'].sum(numeric_only=True)],ignore_index=True)

df1['VALUE']=((values['TOTAL_VOICE_VOWIFI']/values2['TOTAL_VOICE'])*100).round(6)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
#df1=pd.concat([df1,df1.groupby(['EVENT_START_DATE','CAT'],as_index =False)['VALUE'].sum(numeric_only=True)],ignore_index=True)'''
df2=df2[0:0]
df2['VALUE']=((values3['TOTAL_VOICE_VOWIFI']/values4['TOTAL_VOICE'])*100).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('%VoWiFi Min Daily')


# In[30]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[31]:


#'Daily Unique Users -Voice (Mn)'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['DAILY_TOTAL_USERS'].sum()
values3 = values3.replace(0, np.nan)
values3=values3.dropna()
values3=pd.concat([values3,values3.groupby(['EVENT_START_DATE'],as_index =False)['DAILY_TOTAL_USERS'].sum(numeric_only=True)],ignore_index=True)

df2['VALUE']=(values3['DAILY_TOTAL_USERS']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Daily Unique Users -Voice (Mn)')


# In[32]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[33]:


#'Total MOU Usage  (Mn)'

#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)
#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()

values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['TOTAL_MOU_USAGE_ALL_CDR']/1000000).round(6)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values1.drop(values1[values1['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_MOU_USAGE_ALL_CDR']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2=df2.replace(0,np.nan)
df2=df2.dropna(subset=['VALUE'])
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Total MOU Usage  (Mn)')


# In[34]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[35]:


#'Unique customer having only Volte SMS (Mn)'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['VOLTESMS_UU'].sum()
values3 = values3.replace(0, np.nan)
values3=values3.dropna()
values3=pd.concat([values3,values3.groupby(['EVENT_START_DATE'],as_index =False)['VOLTESMS_UU'].sum(numeric_only=True)],ignore_index=True)

df2['VALUE']=(values3['VOLTESMS_UU']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Unique customer having only Volte SMS (Mn)')


# In[36]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[37]:


#'VoLTE MOU Daily (Mn)'


#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum()
values1 = values1.replace(0, np.nan)
values1=values1.dropna()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum(numeric_only=True)],ignore_index=True)
#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum()
values3 = values3.replace(0, np.nan)
values3=values3.dropna()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['TOTAL_VOICE_VOLTE_MOU']/1000000).round(6)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOLTE_MOU']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('VoLTE MOU Daily (Mn)')


# In[38]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[39]:


#'VoLTE UU Daily (Mn)'


#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum()
values1 = values1.replace(0, np.nan)
values1=values1.dropna()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum()
values3 = values3.replace(0, np.nan)
values3=values3.dropna()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=values1['TOTAL_VOICE_VOLTE_UU']/1000000
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=values3['TOTAL_VOICE_VOLTE_UU']/1000000
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('VoLTE UU Daily (Mn)')


# In[40]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[41]:


#'Vowif MOU /Volte MOU'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_MOU'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values['TOTAL_VOICE_VOWIFI']/values2['TOTAL_VOICE_VOLTE_MOU']).round(5)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
#df1=pd.concat([df1,df1.groupby(['EVENT_START_DATE','CAT'],as_index =False)['VALUE'].sum(numeric_only=True)],ignore_index=True)

df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOWIFI']/values4['TOTAL_VOICE_VOLTE_MOU']).round(5)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2=df2.dropna(subset=['VALUE'])
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Vowifi MOU /Volte MOU')


# In[42]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]


# In[43]:


#'VoWiFi Min Daily (Mn)'


#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['TOTAL_VOICE_VOWIFI']/1000000).round(5)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values1.drop(values1[values1['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOWIFI']/1000000).round(5)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('VoWiFi Min Daily (Mn)')


# In[44]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[45]:


#'Vowifi Mou / Total Mou'

#prepaid postpaid
values=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values2=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_MOU_USAGE_ALL_CDR'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values['TOTAL_VOICE_VOWIFI']/values2['TOTAL_MOU_USAGE_ALL_CDR']).round(5)
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values.drop(values[values['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOWIFI']/values4['TOTAL_MOU_USAGE_ALL_CDR']).round(5)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df2=df2.dropna(subset=['VALUE'])
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Vowifi MOU / Total MOU ')


# In[46]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[47]:


#'VoWiFi UU Daily (Mn)'


#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI_UU'].sum()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI_UU'].sum(numeric_only=True)],ignore_index=True)
#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOWIFI_UU'].sum()
values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOWIFI_UU'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['TOTAL_VOICE_VOWIFI_UU']/1000000).round(6)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
df1.drop(df1[df1['CAT'] == 'VODA POSTPAID'].index,inplace=True)
values1.drop(values1[values1['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
#df2["CAT"]=values1['PRE_POST_IND_BI']
#df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_VOICE_VOWIFI_UU']/1000000).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('VoWiFi UU Daily (Mn)')


# In[48]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[49]:


#'offnet'

#prepaid postpaid
values=df2_offnet.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
values2=df3_onnet.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df2_offnet.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
values4=df3_onnet.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values['TOTAL_OTHER_VOICE_VOLTE']/(values2['TOTAL_VI_VOICE_VOLTE']+values['TOTAL_OTHER_VOICE_VOLTE'])*100).round(5).astype(str) + '%'
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df2=df1.copy()
df2["CAT"]=values['PRE_POST_IND_BI']
df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values3['TOTAL_OTHER_VOICE_VOLTE']/(values4['TOTAL_VI_VOICE_VOLTE']+values3['TOTAL_OTHER_VOICE_VOLTE'])*100).round(5).astype(str) + '%'
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('OffNet Daily (%)')


# In[50]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[51]:


#'onnet'

#prepaid postpaid
values=df2_offnet.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum()
values=pd.concat([values,values.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
values2=df3_onnet.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum()
values2=pd.concat([values2,values2.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)

#vi
values3=df2_offnet.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum()
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_OTHER_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
values4=df3_onnet.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum()
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VI_VOICE_VOLTE'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values2['TOTAL_VI_VOICE_VOLTE']/(values2['TOTAL_VI_VOICE_VOLTE']+values['TOTAL_OTHER_VOICE_VOLTE'])*100).round(5).astype(str) + '%'
df1 = df1.assign(CIRCLE_CODE=values['CIRCLE_CODE'], EVENT_START_DATE=values['EVENT_START_DATE'])
df1["CAT"] = values["BRAND"] +" "+ values["PRE_POST_IND_BI"]
df2=df1.copy()
df2["CAT"]=values['PRE_POST_IND_BI']
df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values4['TOTAL_VI_VOICE_VOLTE']/(values4['TOTAL_VI_VOICE_VOLTE']+values3['TOTAL_OTHER_VOICE_VOLTE'])*100).round(5).astype(str) + '%'
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('OnNet Daily (%)')


# In[52]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[53]:


#'Daily 4G Data Volume (PB)'
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['DATA_VOLUME'].sum()
values3=pd.concat([values3,values3.groupby(['EVENT_START_DATE'],as_index =False)['DATA_VOLUME'].sum(numeric_only=True)],ignore_index=True)
values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)


df2['VALUE']=(values3['DATA_VOLUME']/1024/1024/1024).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('Daily 4G Data Volume (PB)')


# In[54]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]


# In[55]:


#'4G UU (Mn)'


#prepaid postpaid
values1=df1_outroam.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum()
values1=pd.concat([values1,values1.groupby(['BRAND','PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)
values11=df1_outroam.groupby(['PRE_POST_IND_BI','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum()
values11=pd.concat([values11,values11.groupby(['PRE_POST_IND_BI','EVENT_START_DATE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)
values12=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum()
values12=pd.concat([values12,values12.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)
values12.drop(values12[values12['BRAND'] == 'VODA'].index,inplace=True)

#vi
values3=df1_outroam.groupby(['EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum()
#values3.drop(values3[values3['BRAND'] == 'VODA'].index,inplace=True)
values3=pd.concat([values3,values3.groupby(['EVENT_START_DATE'],as_index =False)['D_4G_UU_SUBS_CNT'].sum(numeric_only=True)],ignore_index=True)
df1['VALUE']=(values1['D_4G_UU_SUBS_CNT']).round(6)
df1 = df1.assign(CIRCLE_CODE=values1['CIRCLE_CODE'], EVENT_START_DATE=values1['EVENT_START_DATE'])
df1["CAT"] = values1["BRAND"] +" "+ values1["PRE_POST_IND_BI"]
#df1.drop(df1[df1['CAT'] == 'VODAPOSTPAID'].index,inplace=True)
#values1.drop(values1[values1['BRAND'] == 'VODA'].index,inplace=True)
#df2=df1.copy()
'''df2['VALUE']=(values11['D_4G_UU_SUBS_CNT']).round(6)
df2 = df2.assign(CIRCLE_CODE=values11['CIRCLE_CODE'], EVENT_START_DATE=values11['EVENT_START_DATE'],CAT=values11['PRE_POST_IND_BI'])
#df2["CAT"]=values11['PRE_POST_IND_BI']
df1=df1._append(df2)
df2=df2[0:0]
df2=(df1[df1['CAT'] == 'VODA POSTPAID']).copy(deep=True)
df2['CAT']='VODA'
df1=df1._append(df2)
df2=df2[0:0]
df2['VALUE']=(values12['D_4G_UU_SUBS_CNT']).round(6)
df2 = df2.assign(CIRCLE_CODE=values12['CIRCLE_CODE'], EVENT_START_DATE=values12['EVENT_START_DATE'],CAT=values12['BRAND'])
#df2["CAT"]=values12['BRAND']
df1=df1._append(df2)
df2=df2[0:0]'''
df2['VALUE']=(values3['D_4G_UU_SUBS_CNT']).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df1,df2],ignore_index=True).round(6)
df[['KPI']] = df[['KPI']].fillna('4G UU (Mn)')

# In[54]:


df1=df1[0:0]
df2=df2[0:0]
values=values[0:0]
values2=values2[0:0]
values3=values3[0:0]
values4=values4[0:0]

#'%CS Min Daily HOME'
#vi
values3=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum()
values3 = values3.replace(0, np.nan)
values3=values3.dropna()
#values3.drop(values3[values3['USAGE_TYPE'] == 'ROAM_USAGE'].index, inplace = True)
values3=pd.concat([values3,values3.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['TOTAL_VOICE_VOLTE_UU'].sum(numeric_only=True)],ignore_index=True)
values4=df1_outroam.groupby(['BRAND','EVENT_START_DATE','CIRCLE_CODE'],as_index =False)['VOLTESMS_UU'].sum()
values4 = values4.replace(0, np.nan)
values4=values4.dropna()
#values4.drop(values4[values4['USAGE_TYPE'] == 'ROAM_USAGE'].index, inplace = True)
values4=pd.concat([values4,values4.groupby(['BRAND','EVENT_START_DATE'],as_index =False)['VOLTESMS_UU'].sum(numeric_only=True)],ignore_index=True)

df2['VALUE']=((values3['TOTAL_VOICE_VOLTE_UU']/1000000)-(values4['VOLTESMS_UU']/1000000)).round(6)
df2 = df2.assign(CIRCLE_CODE=values3['CIRCLE_CODE'], EVENT_START_DATE=values3['EVENT_START_DATE'])
df2["CAT"]='Vi'
df=df._append([df2],ignore_index=True)
df[['KPI']] = df[['KPI']].fillna('VoLTE UU Ex. SMS')


# In[56]:


df['CIRCLE_CODE'].fillna('Total',inplace=True)
quad={'MH':1,'GJ':1,'MU':1,'DL':1,'WB':1,'KO':1,'UW':1,'UE':1,'KL':1,'MP':1,'PB':2,'HR':2,'AP':3,'KK':3,'RJ':3,'TN':3
      ,'CHN':3,'AS':4,'NE':4,'OR':4,'BH':4,'JK':4,'HP':4,'Total':'Total'}
df['QUAD']=df['CIRCLE_CODE'].map(quad)
df=df.iloc[:,[0,3,2,5,1,4]]
df.sort_values(by=['KPI','EVENT_START_DATE','CAT'], ascending=False,inplace=True)
df['CAT'] = df['CAT'].replace('VI POSTPAID', 'Vi POSTPAID')
df['CAT'] = df['CAT'].replace('VI PREPAID', 'Vi PREPAID')
print(df)
# In[57]:


df.to_csv('D://Quantum//Final//Final1.csv')

