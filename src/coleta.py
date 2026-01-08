import pandas as pd
import numpy as np
from functools import reduce
import os
import sidrapy as sidra


#-------------------
#Coleta Sidra
#--------------------

#* Painel 1
#*--------

#! Produção animal
## Preciso encontrar uma fonte de dados monetárias da produção animal, essa apenas possui as cabeças de gado 


#    ''' 2670  Bovino
#     2675  Bubalino
#     2672  Equino
#     32794  Suíno - total
#     32795  Suíno - matrizes de suínos
#     2681  Caprino
#     2677  Ovino
#     32796  Galináceos - total
#     32793  Galináceos - galinhas
#     2680  Codornas'''


# list_ani = ('2670', '2675', '2672', '32764','2681','2677', '32796','2680')

prod_ani = sidra.get_table(
    table_code= 3939,
    territorial_level='3',
    ibge_territorial_code='all',
    variable='105', #completar
    period='2012-2023',
    classifications= {'79':'all'},
    header='n'
)
prod_ani


#! Produção agrícola

prod_agri =  sidra.get_table(
    table_code= 5457,
    territorial_level='3',
    ibge_territorial_code='all',
    variable='215',
    period='2012-2023',
    classifications='',
    header='n'
)
prod_agri


#* Painel 2
#*---------

#! IPP - com pré-tratamento

#função de tratamento
def tidy_ipp (df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    #tratamento dos valores (NI)
    out['V'] = pd.to_numeric(out["V"], errors= "coerce")
    
    # passa a df para datetime e pega o último valor do mês
    out['D2C'] = pd.to_datetime(out['D2C'].astype(str), format="%Y%m", errors= "coerce") + pd.offsets.MonthEnd(0)
    
    out = out.rename(columns={
        "V" : "indice",
        "D2C" : "date",
        "D4N" : "setor",
        
        
    })
    out = out[['date','setor','indice']]     
    return out

    

#coleta

ipp_raw = sidra.get_table(
    table_code=6903,
    territorial_level='1',        
    ibge_territorial_code='1',     
    variable="10008",            
    period='201201'+'-''202510',
    classifications={'842': '46611'},
    header="n"
)

ipp_raw

ipp_pre1 =  tidy_ipp(ipp_raw)
ipp_pre1

ipp_raw2 = sidra.get_table(
    table_code=6903,
    territorial_level='1',        
    ibge_territorial_code='1',     
    variable="10008",            
    period='201201'+'-''202510',
    classifications={'842': '46618'},
    header="n"
)

ipp_raw2

ipp_pre2 =  tidy_ipp(ipp_raw2)
ipp_pre2

ipp_final_pre = [ipp_pre1, ipp_pre2]
ipp_final = reduce (
    lambda left, right: pd.merge(left, right, on="date", how="outer"),
    ipp_final_pre
)
                   

ipp_final


#! Grau de insdustrialização (VTI e VBPI)

# VTI




#VBPI