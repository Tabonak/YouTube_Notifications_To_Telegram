import requests
import telebot
import time
import openpyxl

API_TOKEN = '<API_TOKEN>'
chatid = '<CHAT_ID_TG>'

bot = telebot.TeleBot(API_TOKEN)

API_TOKEN_U= '<API_TOKEN_USER>'
channel_id= '<CHANNEL_ID>'

url = "https://www.googleapis.com/youtube/v3/search?"

params = {
    'part': 'snippet',
    'channelId': channel_id,
    'order': 'date',
    'key': API_TOKEN_U
}

wb = openpyxl.load_workbook('last_videos.xlsx')
ws = wb['Sheet1']
video = [ws['A1'].value, ws['A2'].value, ws['A3'].value, ws['A4'].value, ws['A5'].value]
while True:
    r = requests.get(url=url, params=params)
    r1 = r.json()
    try:
        for items in range(0, 5):
            r2 = r1["items"][items]["snippet"]["title"]
            r3 = r1["items"][items]["id"]["videoId"]
            if r2 not in video:
                ws.insert_rows(1)
                ws['A1'].value = r2
                ws['B1'].value = r3
                ws.delete_rows(6)
                try:
                    bot.send_message(chatid, "У вас вышло новое видео \"" + r2 + "\"" + " смотри скорее здесь: https://www.youtube.com/watch?v=" + r3)
                except:
                    bot.send_message(chatid, "У вас вышло новое видео \"" + r2+"\""+" смотри скорее здесь: https://www.youtube.com/shorts/"+r3)
                wb.save('last_videos.xlsx')
        wb.close()
        time.sleep(864)
    except:
        pass
        wb.close()
        time.sleep(864)
