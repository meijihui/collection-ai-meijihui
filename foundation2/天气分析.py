import  requests
import csv
data_list_hour = []
data_list_daily = []
url="https://historical-forecast-api.open-meteo.com/v1/forecast?latitude=26.05942&longitude=119.198&start_date=2024-01-01&end_date=2024-12-31&daily=temperature_2m_max,temperature_2m_min,sunshine_duration,temperature_2m_mean,precipitation_sum&hourly=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,cloud_cover,wind_speed_10m,wind_direction_10m,shortwave_radiation_instant,is_day&timezone=Asia/Shanghai"
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0"}

resp=requests.get(url=url,headers=headers)
rows=resp.json()
hourly = rows["hourly"]
daily = rows["daily"]
for i in range(len(hourly["time"])):
    time = hourly["time"][i]
    tep = hourly["temperature_2m"][i]
    relative_humidity_2m=(hourly["relative_humidity_2m"][i])
    apparent_temperature=(hourly["apparent_temperature"][i])
    precipitation=(hourly["precipitation"][i])
    weather_code=(hourly["weather_code"][i])
    cloud_cover=(hourly["cloud_cover"][i])
    wind_speed_10m=(hourly["wind_speed_10m"][i])
    wind_direction_10m=(hourly["wind_direction_10m"][i])
    shortwave_radiation_instant=(hourly["shortwave_radiation_instant"][i])
    is_day=(hourly["is_day"][i])

    data_list_hour.append({
        "每小时": time,
        "温度，2 米": tep,
        "相对湿度，2 米": relative_humidity_2m,
        "体感温度": apparent_temperature,
        "降水，雨 + 雪": precipitation,
        "天气代码": weather_code,
        "总云量":cloud_cover,
        "风速，10 米": wind_speed_10m,
        "风向，10 米":wind_direction_10m,
        "短波太阳辐射 GHI，即时":shortwave_radiation_instant,
        "是白天还是黑夜":is_day,
                    })
with open ('temperature_hour.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=["每小时",
        "温度，2 米",
        "相对湿度，2 米",
        "体感温度",
        "降水，雨 + 雪",
        "天气代码",
        "总云量",
        "风速，10 米",
        "风向，10 米",
        "短波太阳辐射 GHI，即时",
        "是白天还是黑夜",])
    writer.writeheader()
    writer.writerows(data_list_hour)
for i in range(len(daily["time"])):
    daily_time=daily["time"][i]
    temperature_2m_mean=(daily["temperature_2m_mean"][i])
    temperature_2m_max=(daily["temperature_2m_max"][i])
    temperature_2m_min=(daily["temperature_2m_min"][i])
    precipitation_sum=(daily["precipitation_sum"][i])
    sunshine_duration=(daily["sunshine_duration"][i])
    data_list_daily.append({
        '日期':daily_time,
        '平均温度，2 米':temperature_2m_mean,
        '最高温度，2 米':temperature_2m_max,
        '最低温度，2 米':temperature_2m_min,
        '降水量':precipitation_sum,
        '日照时长':sunshine_duration
    })
with open ('temperature_daily.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=[
        "日期",
        "平均温度，2 米",
        "最高温度，2 米",
        "最低温度，2 米",
        "降水量",
        "日照时长",
        ])
    writer.writeheader()
    writer.writerows(data_list_daily)
print("打印完成")
