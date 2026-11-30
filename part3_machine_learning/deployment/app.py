from datetime import datetime
from typing import Literal
import json
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from pathlib import Path
import numpy as np
DEFAULT_MODEL = Path(__file__).resolve().parent.parent / "model" / "task6"
WEATHER=['Clear','Clouds','Drizzle','Fog','Haze','Mist','Rain','Smoke','Snow','Squall','Thunderstorm']
FEATURES=['hour','day_of_week','month','is_weekend','is_holiday','hour_sin','hour_cos','day_of_week_sin','day_of_week_cos','temp_c','rain_1h','snow_1h','clouds_all','is_raining','is_snowing','is_low_visibility']+['wm_'+w.lower() for w in WEATHER]
def prepare(df):
    df=df.copy(); dt=pd.to_datetime(df.date_time)
    df['hour'],df['day_of_week'],df['month']=dt.dt.hour,dt.dt.dayofweek,dt.dt.month
    df['is_weekend']=(df.day_of_week>=5).astype(int)
    for c,p in [('hour',24),('day_of_week',7)]:
        df[c+'_sin']=np.sin(2*np.pi*df[c]/p); df[c+'_cos']=np.cos(2*np.pi*df[c]/p)
    df['is_raining']=(df.rain_1h>0).astype(int); df['is_snowing']=(df.snow_1h>0).astype(int)
    df['is_low_visibility']=df.weather_main.isin(['Fog','Mist','Haze','Smoke']).astype(int)
    for w in WEATHER: df['wm_'+w.lower()]=(df.weather_main==w).astype(int)
    return df[FEATURES].astype(float)

app=FastAPI(title='Traffic Volume Prediction API')
class TrafficInput(BaseModel):
    date_time: datetime
    is_holiday: Literal[0,1]=0
    weather_main: Literal['Clear','Clouds','Drizzle','Fog','Haze','Mist','Rain','Smoke','Snow','Squall','Thunderstorm']
    temp_c: float=Field(ge=-80,le=70)
    rain_1h: float=Field(ge=0)
    snow_1h: float=Field(ge=0)
    clouds_all: float=Field(ge=0,le=100)
@app.get('/health')
def health():
    return {'status':'ready' if (DEFAULT_MODEL/'task6_deployed_model.pkl').exists() else 'model_missing'}
@app.post('/predict')
def predict(request: TrafficInput):
    model=joblib.load(DEFAULT_MODEL/'task6_deployed_model.pkl')
    meta=json.loads((DEFAULT_MODEL/'task6_metadata.json').read_text())
    row=request.model_dump() if hasattr(request,'model_dump') else request.dict()
    value=float(model.predict(prepare(pd.DataFrame([row])))[0])
    return {'predicted_traffic_volume':round(max(0,value),2),'unit':'vehicles per hour','model_version':meta['version']}
@app.get('/monitoring')
def monitoring():
    return pd.read_csv(DEFAULT_MODEL/'task6_monitoring.csv').to_dict(orient='records')
