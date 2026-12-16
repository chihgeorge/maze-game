# 梅田 收錄範圍一覽

資料日期 2026-12-04。由 `tools/coverage.py` 從 `data/*.json` 產生，可重跑。
Google 地圖連結只是用我們自己的名稱組成的搜尋網址，資料裡沒有任何來自 Google 的內容。

## 摘要

- 建物：204 棟；另有地下街・車站・通道區塊（zone）共 88 個
- 樓層：378 層（建物）
- 店家：建物內 1297 間；不屬於任何建物的地下通道店 172 間
- 連接器（connector）：127 條（推測 8、未核對 111、桌面核對 8）
- 還沒找到：43 項（PLAN 表 10、unplaced 19、接不到地下通道網的區塊 1、不在資料裡的設施 13）
- 沒有路線的店：323 間，分布在 249 個建物樓層（見第 2 部分 D；頁面顯示的 94 與這個算法不同，見該節說明）
- 頁面排得出路線的建物樓層店家（`tools/zone_reach.js`，用頁面自己的找路程式，從地下通道一個固定起點排到每個區塊）：含推測 1260 / 1699 間（區塊 121 / 454）；只算有來源 694 / 1699 間（區塊 61 / 454）。「只算有來源」不用推測的連接，也不用建物外框推出來的落點

## 第 1 部分　已收錄

樓層寫法：OSM level 0 = 1F，−1 = B1。「通道」欄：地下通道網 = OSM 地下通道有畫在這層；上層通道 = 1F/2F `upper` 通道；只有卡片 = 這層沒有畫通道，只有店家卡片。

### [ヨドバシ梅田タワー](https://www.google.com/maps/search/?api=1&query=%E3%83%A8%E3%83%89%E3%83%90%E3%82%B7%E6%A2%85%E7%94%B0%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（31 間）通道：地下通道網；連接器 `g09` 通道（未核對）
  [HUB](https://www.google.com/maps/search/?api=1&query=HUB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[うまいもん酒場](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%BE%E3%81%84%E3%82%82%E3%82%93%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おっど](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%A3%E3%81%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[さち福や CAFE](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%81%A1%E7%A6%8F%E3%82%84%20CAFE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[しんちゃん](https://www.google.com/maps/search/?api=1&query=%E3%81%97%E3%82%93%E3%81%A1%E3%82%83%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たこ酒場くれおーる](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%93%E9%85%92%E5%A0%B4%E3%81%8F%E3%82%8C%E3%81%8A%E3%83%BC%E3%82%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[みどりの雑貨屋](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%81%A9%E3%82%8A%E3%81%AE%E9%9B%91%E8%B2%A8%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[もつ焼もつ福](https://www.google.com/maps/search/?api=1&query=%E3%82%82%E3%81%A4%E7%84%BC%E3%82%82%E3%81%A4%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[らーめん桐麺](https://www.google.com/maps/search/?api=1&query=%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%E6%A1%90%E9%BA%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サブウェイ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%82%A6%E3%82%A7%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スギ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AE%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ニューすしセンター](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%A5%E3%83%BC%E3%81%99%E3%81%97%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハーベス](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%99%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビストロ酒場ウオスケ](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%82%B9%E3%83%88%E3%83%AD%E9%85%92%E5%A0%B4%E3%82%A6%E3%82%AA%E3%82%B9%E3%82%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ボトルバード](https://www.google.com/maps/search/?api=1&query=%E3%83%9C%E3%83%88%E3%83%AB%E3%83%90%E3%83%BC%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ポンパドウル](https://www.google.com/maps/search/?api=1&query=%E3%83%9D%E3%83%B3%E3%83%91%E3%83%89%E3%82%A6%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マクドナルド](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%AF%E3%83%89%E3%83%8A%E3%83%AB%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中華酒場ワカバヤシ](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E8%8F%AF%E9%85%92%E5%A0%B4%E3%83%AF%E3%82%AB%E3%83%90%E3%83%A4%E3%82%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[函館函太郎](https://www.google.com/maps/search/?api=1&query=%E5%87%BD%E9%A4%A8%E5%87%BD%E5%A4%AA%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[堂山食堂](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B1%B1%E9%A3%9F%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪串カツどて焼金の粉](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E4%B8%B2%E3%82%AB%E3%83%84%E3%81%A9%E3%81%A6%E7%84%BC%E9%87%91%E3%81%AE%E7%B2%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[沖縄物産の店わしたショップ](https://www.google.com/maps/search/?api=1&query=%E6%B2%96%E7%B8%84%E7%89%A9%E7%94%A3%E3%81%AE%E5%BA%97%E3%82%8F%E3%81%97%E3%81%9F%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[漁師酒場あらき](https://www.google.com/maps/search/?api=1&query=%E6%BC%81%E5%B8%AB%E9%85%92%E5%A0%B4%E3%81%82%E3%82%89%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[焼肉ジャパン](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%E3%82%B8%E3%83%A3%E3%83%91%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[竹乃屋](https://www.google.com/maps/search/?api=1&query=%E7%AB%B9%E4%B9%83%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[肉処大阪ブラウン](https://www.google.com/maps/search/?api=1&query=%E8%82%89%E5%87%A6%E5%A4%A7%E9%98%AA%E3%83%96%E3%83%A9%E3%82%A6%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[貢茶](https://www.google.com/maps/search/?api=1&query=%E8%B2%A2%E8%8C%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鈴音](https://www.google.com/maps/search/?api=1&query=%E9%88%B4%E9%9F%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[青山フラワーマーケット](https://www.google.com/maps/search/?api=1&query=%E9%9D%92%E5%B1%B1%E3%83%95%E3%83%A9%E3%83%AF%E3%83%BC%E3%83%9E%E3%83%BC%E3%82%B1%E3%83%83%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[韓time](https://www.google.com/maps/search/?api=1&query=%E9%9F%93time%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：上層通道（1F/2F）；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（2 間）通道：上層通道（1F/2F）；連接器 `x04` 通道（未核對）
  [AINZ & TULPE](https://www.google.com/maps/search/?api=1&query=AINZ%20%26%20TULPE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[バーガーキング](https://www.google.com/maps/search/?api=1&query=%E3%83%90%E3%83%BC%E3%82%AC%E3%83%BC%E3%82%AD%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（13 間）通道：只有卡片；連接器：這層沒有區塊
  [3COINS](https://www.google.com/maps/search/?api=1&query=3COINS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Beau Atout](https://www.google.com/maps/search/?api=1&query=Beau%20Atout%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[FUN](https://www.google.com/maps/search/?api=1&query=FUN%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GU](https://www.google.com/maps/search/?api=1&query=GU%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[LUPIS](https://www.google.com/maps/search/?api=1&query=LUPIS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Luck Rack](https://www.google.com/maps/search/?api=1&query=Luck%20Rack%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Vision Style](https://www.google.com/maps/search/?api=1&query=Vision%20Style%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Wonder Fruits](https://www.google.com/maps/search/?api=1&query=Wonder%20Fruits%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[coca](https://www.google.com/maps/search/?api=1&query=coca%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[earth music & ecology](https://www.google.com/maps/search/?api=1&query=earth%20music%20%26%20ecology%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[お直しラボ](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E7%9B%B4%E3%81%97%E3%83%A9%E3%83%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ジンズ](https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%B3%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（9 間）通道：只有卡片；連接器：這層沒有區塊
  [ABC-MART GRAND STAGE](https://www.google.com/maps/search/?api=1&query=ABC-MART%20GRAND%20STAGE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[AZUL](https://www.google.com/maps/search/?api=1&query=AZUL%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[FLAVA HAT](https://www.google.com/maps/search/?api=1&query=FLAVA%20HAT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GLOBAL WORK](https://www.google.com/maps/search/?api=1&query=GLOBAL%20WORK%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[IKKA LOUNGE](https://www.google.com/maps/search/?api=1&query=IKKA%20LOUNGE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PET PARADISE](https://www.google.com/maps/search/?api=1&query=PET%20PARADISE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[graniph](https://www.google.com/maps/search/?api=1&query=graniph%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スーパースポーツゼビオ](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%BC%E3%83%91%E3%83%BC%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%84%E3%82%BC%E3%83%93%E3%82%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[貢茶](https://www.google.com/maps/search/?api=1&query=%E8%B2%A2%E8%8C%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（7 間）通道：只有卡片；連接器：這層沒有區塊
  [Honeys](https://www.google.com/maps/search/?api=1&query=Honeys%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[THANK YOU MART](https://www.google.com/maps/search/?api=1&query=THANK%20YOU%20MART%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[coca](https://www.google.com/maps/search/?api=1&query=coca%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アニメイト](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%A4%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アートスポーツ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%BC%E3%83%88%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[キャラトラステーション](https://www.google.com/maps/search/?api=1&query=%E3%82%AD%E3%83%A3%E3%83%A9%E3%83%88%E3%83%A9%E3%82%B9%E3%83%86%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイソー](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%BD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（16 間）通道：只有卡片；連接器：這層沒有區塊
  [ART SPORTS](https://www.google.com/maps/search/?api=1&query=ART%20SPORTS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CALL & RESPONSE](https://www.google.com/maps/search/?api=1&query=CALL%20%26%20RESPONSE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[FITNESS Shop](https://www.google.com/maps/search/?api=1&query=FITNESS%20Shop%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GEAR's JAM](https://www.google.com/maps/search/?api=1&query=GEAR%27s%20JAM%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GRAN SAC'S](https://www.google.com/maps/search/?api=1&query=GRAN%20SAC%27S%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HIDE AWAYS](https://www.google.com/maps/search/?api=1&query=HIDE%20AWAYS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LEVI'S](https://www.google.com/maps/search/?api=1&query=LEVI%27S%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[NYS COLLECTION](https://www.google.com/maps/search/?api=1&query=NYS%20COLLECTION%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ROCOCO](https://www.google.com/maps/search/?api=1&query=ROCOCO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SHIRTS PLAZA](https://www.google.com/maps/search/?api=1&query=SHIRTS%20PLAZA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TORUNE](https://www.google.com/maps/search/?api=1&query=TORUNE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TRANS CONTINENTS](https://www.google.com/maps/search/?api=1&query=TRANS%20CONTINENTS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[UNION STATION](https://www.google.com/maps/search/?api=1&query=UNION%20STATION%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ライトオン](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%82%A4%E3%83%88%E3%82%AA%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[眼鏡市場](https://www.google.com/maps/search/?api=1&query=%E7%9C%BC%E9%8F%A1%E5%B8%82%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[石井スポーツ](https://www.google.com/maps/search/?api=1&query=%E7%9F%B3%E4%BA%95%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（10 間）通道：只有卡片；連接器：這層沒有區塊
  [ASICS WALKING](https://www.google.com/maps/search/?api=1&query=ASICS%20WALKING%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[BunBun](https://www.google.com/maps/search/?api=1&query=BunBun%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[REGAL SHOES](https://www.google.com/maps/search/?api=1&query=REGAL%20SHOES%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SUIT SQUARE](https://www.google.com/maps/search/?api=1&query=SUIT%20SQUARE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Swallowtail](https://www.google.com/maps/search/?api=1&query=Swallowtail%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[エイチ・アイ・エス](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%82%A4%E3%83%81%E3%83%BB%E3%82%A2%E3%82%A4%E3%83%BB%E3%82%A8%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[オンデーズ](https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%83%B3%E3%83%87%E3%83%BC%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コンタクトのハートアップ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%B3%E3%82%BF%E3%82%AF%E3%83%88%E3%81%AE%E3%83%8F%E3%83%BC%E3%83%88%E3%82%A2%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ニトリ](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%88%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[洋服の青山](https://www.google.com/maps/search/?api=1&query=%E6%B4%8B%E6%9C%8D%E3%81%AE%E9%9D%92%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（30 間）通道：只有卡片；連接器：這層沒有區塊
  [BAQUET](https://www.google.com/maps/search/?api=1&query=BAQUET%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PORCHETTA](https://www.google.com/maps/search/?api=1&query=PORCHETTA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[barefoot Curry](https://www.google.com/maps/search/?api=1&query=barefoot%20Curry%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[うなぎの中庄](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%AA%E3%81%8E%E3%81%AE%E4%B8%AD%E5%BA%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とんかつ和幸](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%93%E3%81%8B%E3%81%A4%E5%92%8C%E5%B9%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ねぎし](https://www.google.com/maps/search/?api=1&query=%E3%81%AD%E3%81%8E%E3%81%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カプリチョーザ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%97%E3%83%AA%E3%83%81%E3%83%A7%E3%83%BC%E3%82%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タケル](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%82%B1%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ポムの樹](https://www.google.com/maps/search/?api=1&query=%E3%83%9D%E3%83%A0%E3%81%AE%E6%A8%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[京都勝牛](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E9%83%BD%E5%8B%9D%E7%89%9B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[但馬屋](https://www.google.com/maps/search/?api=1&query=%E4%BD%86%E9%A6%AC%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[博多おおやま](https://www.google.com/maps/search/?api=1&query=%E5%8D%9A%E5%A4%9A%E3%81%8A%E3%81%8A%E3%82%84%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[天ぷら寿し米福](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E3%81%B7%E3%82%89%E5%AF%BF%E3%81%97%E7%B1%B3%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[星乃珈琲店](https://www.google.com/maps/search/?api=1&query=%E6%98%9F%E4%B9%83%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[月島もんじゃくうや](https://www.google.com/maps/search/?api=1&query=%E6%9C%88%E5%B3%B6%E3%82%82%E3%82%93%E3%81%98%E3%82%83%E3%81%8F%E3%81%86%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[炭炉まん](https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%82%89%E3%81%BE%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[焼肉の牛太本陣](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%E3%81%AE%E7%89%9B%E5%A4%AA%E6%9C%AC%E9%99%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[神戸元町ドリア](https://www.google.com/maps/search/?api=1&query=%E7%A5%9E%E6%88%B8%E5%85%83%E7%94%BA%E3%83%89%E3%83%AA%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[紅虎餃子房](https://www.google.com/maps/search/?api=1&query=%E7%B4%85%E8%99%8E%E9%A4%83%E5%AD%90%E6%88%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[舎鈴](https://www.google.com/maps/search/?api=1&query=%E8%88%8E%E9%88%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[虎鶏屋](https://www.google.com/maps/search/?api=1&query=%E8%99%8E%E9%B6%8F%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豚と炭火。こぶた家](https://www.google.com/maps/search/?api=1&query=%E8%B1%9A%E3%81%A8%E7%82%AD%E7%81%AB%E3%80%82%E3%81%93%E3%81%B6%E3%81%9F%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[酒場食堂ニューワクラ](https://www.google.com/maps/search/?api=1&query=%E9%85%92%E5%A0%B4%E9%A3%9F%E5%A0%82%E3%83%8B%E3%83%A5%E3%83%BC%E3%83%AF%E3%82%AF%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鉄板肉食堂TEPPACHI](https://www.google.com/maps/search/?api=1&query=%E9%89%84%E6%9D%BF%E8%82%89%E9%A3%9F%E5%A0%82TEPPACHI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[難波千日前釜たけうどん](https://www.google.com/maps/search/?api=1&query=%E9%9B%A3%E6%B3%A2%E5%8D%83%E6%97%A5%E5%89%8D%E9%87%9C%E3%81%9F%E3%81%91%E3%81%86%E3%81%A9%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[香港茶龍](https://www.google.com/maps/search/?api=1&query=%E9%A6%99%E6%B8%AF%E8%8C%B6%E9%BE%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鳥料理藤よし](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E6%96%99%E7%90%86%E8%97%A4%E3%82%88%E3%81%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴橋風月](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E6%A9%8B%E9%A2%A8%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麺屋優光](https://www.google.com/maps/search/?api=1&query=%E9%BA%BA%E5%B1%8B%E5%84%AA%E5%85%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪梅田](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（9 間）通道：只有卡片；連接器：這層沒有區塊
  [1ポンドのステーキハンバーグタケル](https://www.google.com/maps/search/?api=1&query=1%E3%83%9D%E3%83%B3%E3%83%89%E3%81%AE%E3%82%B9%E3%83%86%E3%83%BC%E3%82%AD%E3%83%8F%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B0%E3%82%BF%E3%82%B1%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Salon de Royal](https://www.google.com/maps/search/?api=1&query=Salon%20de%20Royal%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Tendon Tenkushi Kushikatsu Ishinoya](https://www.google.com/maps/search/?api=1&query=Tendon%20Tenkushi%20Kushikatsu%20Ishinoya%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[だし藏 だし茶漬け](https://www.google.com/maps/search/?api=1&query=%E3%81%A0%E3%81%97%E8%97%8F%20%E3%81%A0%E3%81%97%E8%8C%B6%E6%BC%AC%E3%81%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[インデアンカレー](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%B3%E3%83%87%E3%82%A2%E3%83%B3%E3%82%AB%E3%83%AC%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[成城石井](https://www.google.com/maps/search/?api=1&query=%E6%88%90%E5%9F%8E%E7%9F%B3%E4%BA%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[東春閣](https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E6%98%A5%E9%96%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[田毎そば](https://www.google.com/maps/search/?api=1&query=%E7%94%B0%E6%AF%8E%E3%81%9D%E3%81%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[青冥](https://www.google.com/maps/search/?api=1&query=%E9%9D%92%E5%86%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（9 間）通道：只有卡片；連接器 `c33` 坡道（未核對）
  [KAWACHI](https://www.google.com/maps/search/?api=1&query=KAWACHI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mending Service](https://www.google.com/maps/search/?api=1&query=Mending%20Service%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コスメキッチン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B9%E3%83%A1%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[デコホーム](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%B3%E3%83%9B%E3%83%BC%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハーブス](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%96%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユザワヤ](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%82%B6%E3%83%AF%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユナイテッドアローズ グリーンレーベル](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%8A%E3%82%A4%E3%83%86%E3%83%83%E3%83%89%E3%82%A2%E3%83%AD%E3%83%BC%E3%82%BA%20%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%B3%E3%83%AC%E3%83%BC%E3%83%99%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三井住友銀行](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E4%BD%8F%E5%8F%8B%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[上島珈琲店](https://www.google.com/maps/search/?api=1&query=%E4%B8%8A%E5%B3%B6%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（28 間）通道：上層通道（1F/2F）；連接器 `x01` 電梯（未核對）
  [3COINS](https://www.google.com/maps/search/?api=1&query=3COINS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PHOENIX](https://www.google.com/maps/search/?api=1&query=PHOENIX%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PatSat](https://www.google.com/maps/search/?api=1&query=PatSat%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Samantha Vega](https://www.google.com/maps/search/?api=1&query=Samantha%20Vega%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Seattle's Best Coffee](https://www.google.com/maps/search/?api=1&query=Seattle%27s%20Best%20Coffee%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Soup Stock Tokyo](https://www.google.com/maps/search/?api=1&query=Soup%20Stock%20Tokyo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Taco Bell](https://www.google.com/maps/search/?api=1&query=Taco%20Bell%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おにぎり家一粒](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%AB%E3%81%8E%E3%82%8A%E5%AE%B6%E4%B8%80%E7%B2%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[どうとんぼり神座](https://www.google.com/maps/search/?api=1&query=%E3%81%A9%E3%81%86%E3%81%A8%E3%82%93%E3%81%BC%E3%82%8A%E7%A5%9E%E5%BA%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[むさし乃](https://www.google.com/maps/search/?api=1&query=%E3%82%80%E3%81%95%E3%81%97%E4%B9%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アフタヌーンティーリビング](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%95%E3%82%BF%E3%83%8C%E3%83%BC%E3%83%B3%E3%83%86%E3%82%A3%E3%83%BC%E3%83%AA%E3%83%93%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カスカード](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%82%B9%E3%82%AB%E3%83%BC%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カフェ・ド・クリエ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%95%E3%82%A7%E3%83%BB%E3%83%89%E3%83%BB%E3%82%AF%E3%83%AA%E3%82%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[キーフェル](https://www.google.com/maps/search/?api=1&query=%E3%82%AD%E3%83%BC%E3%83%95%E3%82%A7%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グレディ ブリリアン](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AC%E3%83%87%E3%82%A3%20%E3%83%96%E3%83%AA%E3%83%AA%E3%82%A2%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ココカラファイン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B3%E3%82%AB%E3%83%A9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タビオメン](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%93%E3%82%AA%E3%83%A1%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[ビクター](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%82%AF%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ミオール](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%82%AA%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[レゴストア](https://www.google.com/maps/search/?api=1&query=%E3%83%AC%E3%82%B4%E3%82%B9%E3%83%88%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ロッテリア](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%83%E3%83%86%E3%83%AA%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[煮干しらーめん玉五郎](https://www.google.com/maps/search/?api=1&query=%E7%85%AE%E5%B9%B2%E3%81%97%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%E7%8E%89%E4%BA%94%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[獅子林](https://www.google.com/maps/search/?api=1&query=%E7%8D%85%E5%AD%90%E6%9E%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[紀伊國屋書店](https://www.google.com/maps/search/?api=1&query=%E7%B4%80%E4%BC%8A%E5%9C%8B%E5%B1%8B%E6%9B%B8%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[赤のれん](https://www.google.com/maps/search/?api=1&query=%E8%B5%A4%E3%81%AE%E3%82%8C%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[赤白](https://www.google.com/maps/search/?api=1&query=%E8%B5%A4%E7%99%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（22 間）通道：只有卡片；連接器 `x01` 電梯（未核對）、`x02` 電梯（未核對）
  [Dr.ストレッチ](https://www.google.com/maps/search/?api=1&query=Dr.%E3%82%B9%E3%83%88%E3%83%AC%E3%83%83%E3%83%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PatSat](https://www.google.com/maps/search/?api=1&query=PatSat%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[QBハウス](https://www.google.com/maps/search/?api=1&query=QB%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[asnas exp-b](https://www.google.com/maps/search/?api=1&query=asnas%20exp-b%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[みずほ証券](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%81%9A%E3%81%BB%E8%A8%BC%E5%88%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[みずほ銀行](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%81%9A%E3%81%BB%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アトリエ ハルカ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%88%E3%83%AA%E3%82%A8%20%E3%83%8F%E3%83%AB%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カラーフィールド](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%A9%E3%83%BC%E3%83%95%E3%82%A3%E3%83%BC%E3%83%AB%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チュチュアンナ](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%83%A5%E3%83%81%E3%83%A5%E3%82%A2%E3%83%B3%E3%83%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フレッズカフェ](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%AC%E3%83%83%E3%82%BA%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ブックファースト](https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%83%E3%82%AF%E3%83%95%E3%82%A1%E3%83%BC%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ミスタードーナツ](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%89%E3%83%BC%E3%83%8A%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユニクロ](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%8B%E3%82%AF%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大和証券](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%92%8C%E8%A8%BC%E5%88%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[成城石井](https://www.google.com/maps/search/?api=1&query=%E6%88%90%E5%9F%8E%E7%9F%B3%E4%BA%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[星乃珈琲店](https://www.google.com/maps/search/?api=1&query=%E6%98%9F%E4%B9%83%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[果汁屋](https://www.google.com/maps/search/?api=1&query=%E6%9E%9C%E6%B1%81%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[若菜そば](https://www.google.com/maps/search/?api=1&query=%E8%8B%A5%E8%8F%9C%E3%81%9D%E3%81%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[高木鮮魚店](https://www.google.com/maps/search/?api=1&query=%E9%AB%98%E6%9C%A8%E9%AE%AE%E9%AD%9A%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（7 間）通道：只有卡片；連接器 `c34` 電梯（未核對）、`x02` 電梯（未核對）
  [PatSat](https://www.google.com/maps/search/?api=1&query=PatSat%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おさかなキッチン](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%95%E3%81%8B%E3%81%AA%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×3、[阪急そば](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%81%9D%E3%81%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪駅前第1ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC1%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（49 間）通道：只有卡片；連接器 `g01` 通道（未核對）、`g06` 樓梯（桌面核對）、`w01` 電梯（未核對）、`w36` 電扶梯（未核對）
  [BUD](https://www.google.com/maps/search/?api=1&query=BUD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CRAFTROOM](https://www.google.com/maps/search/?api=1&query=CRAFTROOM%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LULUAS](https://www.google.com/maps/search/?api=1&query=LULUAS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[NIRVANA](https://www.google.com/maps/search/?api=1&query=NIRVANA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Relaxation Fine](https://www.google.com/maps/search/?api=1&query=Relaxation%20Fine%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Smile Hand](https://www.google.com/maps/search/?api=1&query=Smile%20Hand%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[la sow](https://www.google.com/maps/search/?api=1&query=la%20sow%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[spice32](https://www.google.com/maps/search/?api=1&query=spice32%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[さかなのくち](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%81%8B%E3%81%AA%E3%81%AE%E3%81%8F%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[すし処いしもん](https://www.google.com/maps/search/?api=1&query=%E3%81%99%E3%81%97%E5%87%A6%E3%81%84%E3%81%97%E3%82%82%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[つかさ屋](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%81%8B%E3%81%95%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[どろ焼酒場](https://www.google.com/maps/search/?api=1&query=%E3%81%A9%E3%82%8D%E7%84%BC%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ひもの野郎](https://www.google.com/maps/search/?api=1&query=%E3%81%B2%E3%82%82%E3%81%AE%E9%87%8E%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ふくじゃ](https://www.google.com/maps/search/?api=1&query=%E3%81%B5%E3%81%8F%E3%81%98%E3%82%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ふらん](https://www.google.com/maps/search/?api=1&query=%E3%81%B5%E3%82%89%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ぶたのくち](https://www.google.com/maps/search/?api=1&query=%E3%81%B6%E3%81%9F%E3%81%AE%E3%81%8F%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まぐろ一徹](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%81%90%E3%82%8D%E4%B8%80%E5%BE%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[らーめんやまちゃん](https://www.google.com/maps/search/?api=1&query=%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%E3%82%84%E3%81%BE%E3%81%A1%E3%82%83%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アイボリー](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%A4%E3%83%9C%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[インド料理ミラ](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%B3%E3%83%89%E6%96%99%E7%90%86%E3%83%9F%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カレーショップ ミクロ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E3%83%9F%E3%82%AF%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[シスターブラウン](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%96%E3%83%A9%E3%82%A6%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[一二三堂鍼灸院](https://www.google.com/maps/search/?api=1&query=%E4%B8%80%E4%BA%8C%E4%B8%89%E5%A0%82%E9%8D%BC%E7%81%B8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中国気功整体院](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E5%9B%BD%E6%B0%97%E5%8A%9F%E6%95%B4%E4%BD%93%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中華居酒屋](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E8%8F%AF%E5%B1%85%E9%85%92%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[串揚げたぬき](https://www.google.com/maps/search/?api=1&query=%E4%B8%B2%E6%8F%9A%E3%81%92%E3%81%9F%E3%81%AC%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[吉豊](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E8%B1%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[呑み処りんご屋](https://www.google.com/maps/search/?api=1&query=%E5%91%91%E3%81%BF%E5%87%A6%E3%82%8A%E3%82%93%E3%81%94%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[呑み処九州もん](https://www.google.com/maps/search/?api=1&query=%E5%91%91%E3%81%BF%E5%87%A6%E4%B9%9D%E5%B7%9E%E3%82%82%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[呑処大阪梅田ブラウン](https://www.google.com/maps/search/?api=1&query=%E5%91%91%E5%87%A6%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E3%83%96%E3%83%A9%E3%82%A6%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[喫茶モクバ](https://www.google.com/maps/search/?api=1&query=%E5%96%AB%E8%8C%B6%E3%83%A2%E3%82%AF%E3%83%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大富豪](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%AF%8C%E8%B1%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[屯舎 喜酔](https://www.google.com/maps/search/?api=1&query=%E5%B1%AF%E8%88%8E%20%E5%96%9C%E9%85%94%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[彦寿司](https://www.google.com/maps/search/?api=1&query=%E5%BD%A6%E5%AF%BF%E5%8F%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[徳田酒店](https://www.google.com/maps/search/?api=1&query=%E5%BE%B3%E7%94%B0%E9%85%92%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[愉快酒場](https://www.google.com/maps/search/?api=1&query=%E6%84%89%E5%BF%AB%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新世界串カツいっとく](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E4%B8%96%E7%95%8C%E4%B8%B2%E3%82%AB%E3%83%84%E3%81%84%E3%81%A3%E3%81%A8%E3%81%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅田スタンプ](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[立呑み処和](https://www.google.com/maps/search/?api=1&query=%E7%AB%8B%E5%91%91%E3%81%BF%E5%87%A6%E5%92%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[立呑パーラー](https://www.google.com/maps/search/?api=1&query=%E7%AB%8B%E5%91%91%E3%83%91%E3%83%BC%E3%83%A9%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[第一ギフト](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC%E4%B8%80%E3%82%AE%E3%83%95%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[花と緑のフラワーガーデン](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E3%81%A8%E7%B7%91%E3%81%AE%E3%83%95%E3%83%A9%E3%83%AF%E3%83%BC%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[買取本舗ドットコム](https://www.google.com/maps/search/?api=1&query=%E8%B2%B7%E5%8F%96%E6%9C%AC%E8%88%97%E3%83%89%E3%83%83%E3%83%88%E3%82%B3%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[酒菜やいしもん](https://www.google.com/maps/search/?api=1&query=%E9%85%92%E8%8F%9C%E3%82%84%E3%81%84%E3%81%97%E3%82%82%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[銀座屋](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%BA%A7%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[青空](https://www.google.com/maps/search/?api=1&query=%E9%9D%92%E7%A9%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鞄や](https://www.google.com/maps/search/?api=1&query=%E9%9E%84%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（15 間）通道：只有卡片；連接器 `c20` 樓梯（桌面核對）、`c21` 通道（未核對）、`w01` 電梯（未核對）、`w02` 電梯（未核對）、`w36` 電扶梯（未核對）、`w37` 電扶梯（未核對）
  [Galette](https://www.google.com/maps/search/?api=1&query=Galette%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mockba](https://www.google.com/maps/search/?api=1&query=Mockba%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[RAPUR](https://www.google.com/maps/search/?api=1&query=RAPUR%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Sherlock Holmes](https://www.google.com/maps/search/?api=1&query=Sherlock%20Holmes%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TREVOR DE'RTISAN](https://www.google.com/maps/search/?api=1&query=TREVOR%20DE%27RTISAN%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サカバ第一](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%AB%E3%83%90%E7%AC%AC%E4%B8%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スパイスカレーRoche](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%91%E3%82%A4%E3%82%B9%E3%82%AB%E3%83%AC%E3%83%BCRoche%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ツキテラス](https://www.google.com/maps/search/?api=1&query=%E3%83%84%E3%82%AD%E3%83%86%E3%83%A9%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドトールコーヒーショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%88%E3%83%BC%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マヅラ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%85%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[リラクゼーションPeace](https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%83%A9%E3%82%AF%E3%82%BC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3Peace%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三起](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E8%B5%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[今井きしょう](https://www.google.com/maps/search/?api=1&query=%E4%BB%8A%E4%BA%95%E3%81%8D%E3%81%97%E3%82%87%E3%81%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[全身マッサージコリ研究所](https://www.google.com/maps/search/?api=1&query=%E5%85%A8%E8%BA%AB%E3%83%9E%E3%83%83%E3%82%B5%E3%83%BC%E3%82%B8%E3%82%B3%E3%83%AA%E7%A0%94%E7%A9%B6%E6%89%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[理容ユイ](https://www.google.com/maps/search/?api=1&query=%E7%90%86%E5%AE%B9%E3%83%A6%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（8 間）通道：只有卡片；連接器 `w02` 電梯（未核對）、`w04` 通道（未核對）、`w37` 電扶梯（未核對）
  [お弁当物語](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E5%BC%81%E5%BD%93%E7%89%A9%E8%AA%9E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ウインザーラケットショップ](https://www.google.com/maps/search/?api=1&query=%E3%82%A6%E3%82%A4%E3%83%B3%E3%82%B6%E3%83%BC%E3%83%A9%E3%82%B1%E3%83%83%E3%83%88%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ジャンヌダルク](https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%8C%E3%83%80%E3%83%AB%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイコクドラッグ](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%B3%E3%82%AF%E3%83%89%E3%83%A9%E3%83%83%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[信長書店](https://www.google.com/maps/search/?api=1&query=%E4%BF%A1%E9%95%B7%E6%9B%B8%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大林](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E6%9E%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪厚生信用金庫](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E5%8E%9A%E7%94%9F%E4%BF%A1%E7%94%A8%E9%87%91%E5%BA%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[旨いもん酒場章](https://www.google.com/maps/search/?api=1&query=%E6%97%A8%E3%81%84%E3%82%82%E3%82%93%E9%85%92%E5%A0%B4%E7%AB%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪駅](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：地下通道網；連接器 `c27` 通道（未核對）
  [マクドナルド](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%AF%E3%83%89%E3%83%8A%E3%83%AB%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マツモトキヨシ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%84%E3%83%A2%E3%83%88%E3%82%AD%E3%83%A8%E3%82%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（55 間）通道：上層通道（1F/2F）；連接器 `c24` 通道（未核對）、`v72` 電扶梯（未核對）、`c37` 通道（未核對）
  [551蓬莱](https://www.google.com/maps/search/?api=1&query=551%E8%93%AC%E8%8E%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[A-1 BAKERY](https://www.google.com/maps/search/?api=1&query=A-1%20BAKERY%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Dream Shop Lottery](https://www.google.com/maps/search/?api=1&query=Dream%20Shop%20Lottery%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[FOXY LASH](https://www.google.com/maps/search/?api=1&query=FOXY%20LASH%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HUB](https://www.google.com/maps/search/?api=1&query=HUB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LaPalette](https://www.google.com/maps/search/?api=1&query=LaPalette%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[OPAQUE.CLIP](https://www.google.com/maps/search/?api=1&query=OPAQUE.CLIP%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[coca](https://www.google.com/maps/search/?api=1&query=coca%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[episode](https://www.google.com/maps/search/?api=1&query=episode%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[fiveran Osaka Coffee BASE](https://www.google.com/maps/search/?api=1&query=fiveran%20Osaka%20Coffee%20BASE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[index pres](https://www.google.com/maps/search/?api=1&query=index%20pres%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[piccoro](https://www.google.com/maps/search/?api=1&query=piccoro%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[いかり](https://www.google.com/maps/search/?api=1&query=%E3%81%84%E3%81%8B%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[からふね屋CAFE](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%82%89%E3%81%B5%E3%81%AD%E5%B1%8BCAFE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[こなな](https://www.google.com/maps/search/?api=1&query=%E3%81%93%E3%81%AA%E3%81%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ろうきん](https://www.google.com/maps/search/?api=1&query=%E3%82%8D%E3%81%86%E3%81%8D%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[エキドンキ](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%82%AD%E3%83%89%E3%83%B3%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[クリスピー・クリーム・ドーナツ](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%AA%E3%82%B9%E3%83%94%E3%83%BC%E3%83%BB%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%BB%E3%83%89%E3%83%BC%E3%83%8A%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ココカラファイン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B3%E3%82%AB%E3%83%A9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サブウェイ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%82%A6%E3%82%A7%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×5、[セブン銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×4、[デリカフェ・キッチン](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%83%AA%E3%82%AB%E3%83%95%E3%82%A7%E3%83%BB%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×3、[ビオラル](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%82%AA%E3%83%A9%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ブックスタジオ](https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%83%E3%82%AF%E3%82%B9%E3%82%BF%E3%82%B8%E3%82%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[上海バール](https://www.google.com/maps/search/?api=1&query=%E4%B8%8A%E6%B5%B7%E3%83%90%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[串かつ松葉](https://www.google.com/maps/search/?api=1&query=%E4%B8%B2%E3%81%8B%E3%81%A4%E6%9D%BE%E8%91%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[二代目一幸舎](https://www.google.com/maps/search/?api=1&query=%E4%BA%8C%E4%BB%A3%E7%9B%AE%E4%B8%80%E5%B9%B8%E8%88%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北新地さつま](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E6%96%B0%E5%9C%B0%E3%81%95%E3%81%A4%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[回転寿司がんこ](https://www.google.com/maps/search/?api=1&query=%E5%9B%9E%E8%BB%A2%E5%AF%BF%E5%8F%B8%E3%81%8C%E3%82%93%E3%81%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[宝くじ](https://www.google.com/maps/search/?api=1&query=%E5%AE%9D%E3%81%8F%E3%81%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[旅弁当](https://www.google.com/maps/search/?api=1&query=%E6%97%85%E5%BC%81%E5%BD%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[日本旅行](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E6%9C%AC%E6%97%85%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[昼酒場こみち](https://www.google.com/maps/search/?api=1&query=%E6%98%BC%E9%85%92%E5%A0%B4%E3%81%93%E3%81%BF%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[氷見うどん麺つるり](https://www.google.com/maps/search/?api=1&query=%E6%B0%B7%E8%A6%8B%E3%81%86%E3%81%A9%E3%82%93%E9%BA%BA%E3%81%A4%E3%82%8B%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[洋麺屋五右衛門](https://www.google.com/maps/search/?api=1&query=%E6%B4%8B%E9%BA%BA%E5%B1%8B%E4%BA%94%E5%8F%B3%E8%A1%9B%E9%96%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[漁師酒場あらき](https://www.google.com/maps/search/?api=1&query=%E6%BC%81%E5%B8%AB%E9%85%92%E5%A0%B4%E3%81%82%E3%82%89%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[観音屋](https://www.google.com/maps/search/?api=1&query=%E8%A6%B3%E9%9F%B3%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[貢茶](https://www.google.com/maps/search/?api=1&query=%E8%B2%A2%E8%8C%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[道頓堀くくる](https://www.google.com/maps/search/?api=1&query=%E9%81%93%E9%A0%93%E5%A0%80%E3%81%8F%E3%81%8F%E3%82%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[銀座に志かわ](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%BA%A7%E3%81%AB%E5%BF%97%E3%81%8B%E3%82%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麺家大阪みどう](https://www.google.com/maps/search/?api=1&query=%E9%BA%BA%E5%AE%B6%E5%A4%A7%E9%98%AA%E3%81%BF%E3%81%A9%E3%81%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（5 間）通道：只有卡片；連接器 `c29` 通道（桌面核對）、`c38` 通道（未核對）
  [A-1 BAKERY](https://www.google.com/maps/search/?api=1&query=A-1%20BAKERY%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[からふね屋カレー店](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%82%89%E3%81%B5%E3%81%AD%E5%B1%8B%E3%82%AB%E3%83%AC%E3%83%BC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器 `c28` 電梯（未核對）、`c39` 通道（未核對）、`w27` 電扶梯（未核對）
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器 `w27` 電扶梯（未核對）、`w34` 通道（未核對）
  [バール・デルソーレ](https://www.google.com/maps/search/?api=1&query=%E3%83%90%E3%83%BC%E3%83%AB%E3%83%BB%E3%83%87%E3%83%AB%E3%82%BD%E3%83%BC%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ノースゲートビルディング](https://www.google.com/maps/search/?api=1&query=%E3%83%8E%E3%83%BC%E3%82%B9%E3%82%B2%E3%83%BC%E3%83%88%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（5 間）通道：只有卡片；連接器 `w28` 電梯（未核對）
  [Craft Beer Market](https://www.google.com/maps/search/?api=1&query=Craft%20Beer%20Market%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[クリスピー・クリーム・ドーナツ](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%AA%E3%82%B9%E3%83%94%E3%83%BC%E3%83%BB%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%BB%E3%83%89%E3%83%BC%E3%83%8A%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[博多新風 ラーメン食堂](https://www.google.com/maps/search/?api=1&query=%E5%8D%9A%E5%A4%9A%E6%96%B0%E9%A2%A8%20%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%B3%E9%A3%9F%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[貢茶](https://www.google.com/maps/search/?api=1&query=%E8%B2%A2%E8%8C%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（6 間）通道：地下通道網；連接器 `c32` 通道（未核對）、`v60` 電梯（未核對）、`w28` 電梯（未核對）
  [Biople by CosmeKitchen](https://www.google.com/maps/search/?api=1&query=Biople%20by%20CosmeKitchen%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GU](https://www.google.com/maps/search/?api=1&query=GU%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[キュッフェニューミュンヘン](https://www.google.com/maps/search/?api=1&query=%E3%82%AD%E3%83%A5%E3%83%83%E3%83%95%E3%82%A7%E3%83%8B%E3%83%A5%E3%83%BC%E3%83%9F%E3%83%A5%E3%83%B3%E3%83%98%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サラベス](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%A9%E3%83%99%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マクドナルド](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%AF%E3%83%89%E3%83%8A%E3%83%AB%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユニクロ](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%8B%E3%82%AF%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（17 間）通道：地下通道網；連接器 `v60` 電梯（未核對）、`v61` 電梯（未核對）、`c37` 通道（未核對）、`w25` 電扶梯（未核對）
  [ACCEA CAFÉ](https://www.google.com/maps/search/?api=1&query=ACCEA%20CAF%C3%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[AYANOKOJI](https://www.google.com/maps/search/?api=1&query=AYANOKOJI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Amigo](https://www.google.com/maps/search/?api=1&query=Amigo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CHOOTOM SATOH HANAMISE](https://www.google.com/maps/search/?api=1&query=CHOOTOM%20SATOH%20HANAMISE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[JUNO](https://www.google.com/maps/search/?api=1&query=JUNO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LE SPORTSAC](https://www.google.com/maps/search/?api=1&query=LE%20SPORTSAC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PiPPi](https://www.google.com/maps/search/?api=1&query=PiPPi%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SHOLAYERED](https://www.google.com/maps/search/?api=1&query=SHOLAYERED%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[THE BODY SHOP](https://www.google.com/maps/search/?api=1&query=THE%20BODY%20SHOP%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[vacanza](https://www.google.com/maps/search/?api=1&query=vacanza%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[よーじや](https://www.google.com/maps/search/?api=1&query=%E3%82%88%E3%83%BC%E3%81%98%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サンリオ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%AA%E3%82%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[手作市場](https://www.google.com/maps/search/?api=1&query=%E6%89%8B%E4%BD%9C%E5%B8%82%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（19 間）通道：上層通道（1F/2F）；連接器 `v61` 電梯（未核對）、`v62` 電梯（未核對）、`c38` 通道（未核對）、`w25` 電扶梯（未核對）、`w26` 電扶梯（未核對）
  [DIOR](https://www.google.com/maps/search/?api=1&query=DIOR%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[DIPTYQUE](https://www.google.com/maps/search/?api=1&query=DIPTYQUE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[H&F BELX](https://www.google.com/maps/search/?api=1&query=H%26F%20BELX%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[JO MALONE LONDON](https://www.google.com/maps/search/?api=1&query=JO%20MALONE%20LONDON%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[OSAJI](https://www.google.com/maps/search/?api=1&query=OSAJI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PERFUME OIL FACTORY](https://www.google.com/maps/search/?api=1&query=PERFUME%20OIL%20FACTORY%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SABON](https://www.google.com/maps/search/?api=1&query=SABON%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SuiSavon](https://www.google.com/maps/search/?api=1&query=SuiSavon%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TRUFFLE mini](https://www.google.com/maps/search/?api=1&query=TRUFFLE%20mini%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[hince](https://www.google.com/maps/search/?api=1&query=hince%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[john masters organics](https://www.google.com/maps/search/?api=1&query=john%20masters%20organics%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[meeth](https://www.google.com/maps/search/?api=1&query=meeth%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[miramira](https://www.google.com/maps/search/?api=1&query=miramira%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カルディコーヒーファーム](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%AB%E3%83%87%E3%82%A3%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%83%95%E3%82%A1%E3%83%BC%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×3、[伊右衛門カフェ](https://www.google.com/maps/search/?api=1&query=%E4%BC%8A%E5%8F%B3%E8%A1%9B%E9%96%80%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[青山フラワーマーケット](https://www.google.com/maps/search/?api=1&query=%E9%9D%92%E5%B1%B1%E3%83%95%E3%83%A9%E3%83%AF%E3%83%BC%E3%83%9E%E3%83%BC%E3%82%B1%E3%83%83%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（2 間）通道：只有卡片；連接器 `v62` 電梯（未核對）、`c39` 通道（未核對）、`w26` 電扶梯（未核對）、`w29` 電梯（未核對）
  [トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビームス](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%83%BC%E3%83%A0%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器 `w29` 電梯（未核對）、`w30` 電梯（未核對）、`w34` 通道（未核對）
  [nano universe](https://www.google.com/maps/search/?api=1&query=nano%20universe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（3 間）通道：只有卡片；連接器 `w30` 電梯（未核對）、`w31` 電梯（未核對）
  [BASIC AND ACCENT](https://www.google.com/maps/search/?api=1&query=BASIC%20AND%20ACCENT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[UNITED TOKYO](https://www.google.com/maps/search/?api=1&query=UNITED%20TOKYO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[bills](https://www.google.com/maps/search/?api=1&query=bills%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（2 間）通道：只有卡片；連接器 `w31` 電梯（未核對）、`w32` 電梯（未核對）
  [スキンフード](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AD%E3%83%B3%E3%83%95%E3%83%BC%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[無印良品](https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（3 間）通道：只有卡片；連接器 `w32` 電梯（未核對）、`w33` 電梯（未核對）
  [CIO Store](https://www.google.com/maps/search/?api=1&query=CIO%20Store%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ロフト](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%95%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[蔦屋書店](https://www.google.com/maps/search/?api=1&query=%E8%94%A6%E5%B1%8B%E6%9B%B8%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **10F**（2 間）通道：只有卡片；連接器 `w33` 電梯（未核對）
  [博多もつ鍋 おおやま](https://www.google.com/maps/search/?api=1&query=%E5%8D%9A%E5%A4%9A%E3%82%82%E3%81%A4%E9%8D%8B%20%E3%81%8A%E3%81%8A%E3%82%84%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪新世界元祖串かつ だるま](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%96%B0%E4%B8%96%E7%95%8C%E5%85%83%E7%A5%96%E4%B8%B2%E3%81%8B%E3%81%A4%20%E3%81%A0%E3%82%8B%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [グランフロント大阪 北館](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E5%A4%A7%E9%98%AA%20%E5%8C%97%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（4 間）通道：只有卡片；連接器 `v87` 電梯（未核對）
  [ココカラファイン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B3%E3%82%AB%E3%83%A9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[世界のビール博物館](https://www.google.com/maps/search/?api=1&query=%E4%B8%96%E7%95%8C%E3%81%AE%E3%83%93%E3%83%BC%E3%83%AB%E5%8D%9A%E7%89%A9%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[世界のワイン博物館](https://www.google.com/maps/search/?api=1&query=%E4%B8%96%E7%95%8C%E3%81%AE%E3%83%AF%E3%82%A4%E3%83%B3%E5%8D%9A%E7%89%A9%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（12 間）通道：上層通道（1F/2F）；連接器 `v87` 電梯（未核對）、`v88` 電梯（未核對）
  [4℃ BRIDAL](https://www.google.com/maps/search/?api=1&query=4%E2%84%83%20BRIDAL%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Armani Exchange](https://www.google.com/maps/search/?api=1&query=Armani%20Exchange%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[G-Shock Store Osaka](https://www.google.com/maps/search/?api=1&query=G-Shock%20Store%20Osaka%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Kampelmuur](https://www.google.com/maps/search/?api=1&query=Kampelmuur%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mercedes me DOWNSTAIRS COFFEE](https://www.google.com/maps/search/?api=1&query=Mercedes%20me%20DOWNSTAIRS%20COFFEE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ROCKPORT](https://www.google.com/maps/search/?api=1&query=ROCKPORT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Ring Jacket](https://www.google.com/maps/search/?api=1&query=Ring%20Jacket%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Zara Home](https://www.google.com/maps/search/?api=1&query=Zara%20Home%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[art-berg do](https://www.google.com/maps/search/?api=1&query=art-berg%20do%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[土屋鞄製造所](https://www.google.com/maps/search/?api=1&query=%E5%9C%9F%E5%B1%8B%E9%9E%84%E8%A3%BD%E9%80%A0%E6%89%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（7 間）通道：只有卡片；連接器 `c31` 通道（未核對）、`v88` 電梯（未核對）、`v89` 電梯（未核對）
  [AVIREX](https://www.google.com/maps/search/?api=1&query=AVIREX%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Clarks](https://www.google.com/maps/search/?api=1&query=Clarks%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[SENCE OF PLACE by URBAN RESEARCH](https://www.google.com/maps/search/?api=1&query=SENCE%20OF%20PLACE%20by%20URBAN%20RESEARCH%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Samsonite](https://www.google.com/maps/search/?api=1&query=Samsonite%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[auショップ](https://www.google.com/maps/search/?api=1&query=au%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ソフトバンク](https://www.google.com/maps/search/?api=1&query=%E3%82%BD%E3%83%95%E3%83%88%E3%83%90%E3%83%B3%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゾフ](https://www.google.com/maps/search/?api=1&query=%E3%82%BE%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（3 間）通道：只有卡片；連接器 `v89` 電梯（未核對）、`v90` 電梯（未核對）
  [auショップ](https://www.google.com/maps/search/?api=1&query=au%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ニトリ](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%88%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器 `v90` 電梯（未核對）、`v91` 電梯（未核對）
  [Cafe&Meal MUJI](https://www.google.com/maps/search/?api=1&query=Cafe%26Meal%20MUJI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（3 間）通道：只有卡片；連接器 `v91` 電梯（未核對）、`v92` 電梯（未核對）
  [Bose](https://www.google.com/maps/search/?api=1&query=Bose%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HMV](https://www.google.com/maps/search/?api=1&query=HMV%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[好日山荘](https://www.google.com/maps/search/?api=1&query=%E5%A5%BD%E6%97%A5%E5%B1%B1%E8%8D%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（11 間）通道：只有卡片；連接器 `v92` 電梯（未核對）、`v93` 電梯（未核對）
  [BBQ33](https://www.google.com/maps/search/?api=1&query=BBQ33%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LaCazuelo -rojo-](https://www.google.com/maps/search/?api=1&query=LaCazuelo%20-rojo-%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mamma Parma](https://www.google.com/maps/search/?api=1&query=Mamma%20Parma%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Motta Porteno](https://www.google.com/maps/search/?api=1&query=Motta%20Porteno%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Regina](https://www.google.com/maps/search/?api=1&query=Regina%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[bar-ya Riblin](https://www.google.com/maps/search/?api=1&query=bar-ya%20Riblin%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[さわら](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%82%8F%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[しらすくじら](https://www.google.com/maps/search/?api=1&query=%E3%81%97%E3%82%89%E3%81%99%E3%81%8F%E3%81%98%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ひょうたんや](https://www.google.com/maps/search/?api=1&query=%E3%81%B2%E3%82%87%E3%81%86%E3%81%9F%E3%82%93%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アズーロ・ヴェルドゥーラ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%BA%E3%83%BC%E3%83%AD%E3%83%BB%E3%83%B4%E3%82%A7%E3%83%AB%E3%83%89%E3%82%A5%E3%83%BC%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[テムジン](https://www.google.com/maps/search/?api=1&query=%E3%83%86%E3%83%A0%E3%82%B8%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（2 間）通道：只有卡片；連接器 `v93` 電梯（未核對）
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪駅前第2ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC2%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（26 間）通道：只有卡片；連接器 `g02` 通道（桌面核對）、`c22` 樓梯（未核對）、`c23` 坡道（未核對）、`w05` 電梯（未核對）、`w38` 電扶梯（未核對）
  [Yui](https://www.google.com/maps/search/?api=1&query=Yui%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[いわむら](https://www.google.com/maps/search/?api=1&query=%E3%81%84%E3%82%8F%E3%82%80%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[つけ麺 紋次郎](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%81%91%E9%BA%BA%20%E7%B4%8B%E6%AC%A1%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[らーめん　やまちゃん](https://www.google.com/maps/search/?api=1&query=%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%E3%80%80%E3%82%84%E3%81%BE%E3%81%A1%E3%82%83%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイコクドラッグ](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%B3%E3%82%AF%E3%83%89%E3%83%A9%E3%83%83%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[トキワ商会](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%AD%E3%83%AF%E5%95%86%E4%BC%9A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドコモショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%82%B3%E3%83%A2%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ボクのスタンド](https://www.google.com/maps/search/?api=1&query=%E3%83%9C%E3%82%AF%E3%81%AE%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モスバーガー](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%82%B9%E3%83%90%E3%83%BC%E3%82%AC%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北京飯店](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E4%BA%AC%E9%A3%AF%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪駅前第２ビル内郵便局](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC%EF%BC%92%E3%83%93%E3%83%AB%E5%86%85%E9%83%B5%E4%BE%BF%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[居酒屋 きんやま](https://www.google.com/maps/search/?api=1&query=%E5%B1%85%E9%85%92%E5%B1%8B%20%E3%81%8D%E3%82%93%E3%82%84%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[居酒屋 北野](https://www.google.com/maps/search/?api=1&query=%E5%B1%85%E9%85%92%E5%B1%8B%20%E5%8C%97%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[居酒屋 平田](https://www.google.com/maps/search/?api=1&query=%E5%B1%85%E9%85%92%E5%B1%8B%20%E5%B9%B3%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[楼蘭](https://www.google.com/maps/search/?api=1&query=%E6%A5%BC%E8%98%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[祭太鼓](https://www.google.com/maps/search/?api=1&query=%E7%A5%AD%E5%A4%AA%E9%BC%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[至極の麺 華](https://www.google.com/maps/search/?api=1&query=%E8%87%B3%E6%A5%B5%E3%81%AE%E9%BA%BA%20%E8%8F%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[虎ノ王](https://www.google.com/maps/search/?api=1&query=%E8%99%8E%E3%83%8E%E7%8E%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豚々亭](https://www.google.com/maps/search/?api=1&query=%E8%B1%9A%E3%80%85%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[金明飯店](https://www.google.com/maps/search/?api=1&query=%E9%87%91%E6%98%8E%E9%A3%AF%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[餃子の王将](https://www.google.com/maps/search/?api=1&query=%E9%A4%83%E5%AD%90%E3%81%AE%E7%8E%8B%E5%B0%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鯨おでん くじらや](https://www.google.com/maps/search/?api=1&query=%E9%AF%A8%E3%81%8A%E3%81%A7%E3%82%93%20%E3%81%8F%E3%81%98%E3%82%89%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麺屋7.5Hz](https://www.google.com/maps/search/?api=1&query=%E9%BA%BA%E5%B1%8B7.5Hz%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（10 間）通道：只有卡片；連接器 `c19` 通道（桌面核對）、`c21` 通道（未核對）、`w05` 電梯（未核對）、`w06` 電梯（未核對）、`w38` 電扶梯（未核對）、`w39` 電扶梯（未核對）
  [cut-A](https://www.google.com/maps/search/?api=1&query=cut-A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[つるつる庵](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%82%8B%E3%81%A4%E3%82%8B%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グリル北斗星](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%E5%8C%97%E6%96%97%E6%98%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コロンボ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%AD%E3%83%B3%E3%83%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サカグラ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%AB%E3%82%B0%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北京整体院](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E4%BA%AC%E6%95%B4%E4%BD%93%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新・酒場なじみ野](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E3%83%BB%E9%85%92%E5%A0%B4%E3%81%AA%E3%81%98%E3%81%BF%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[肴屋 あしか](https://www.google.com/maps/search/?api=1&query=%E8%82%B4%E5%B1%8B%20%E3%81%82%E3%81%97%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豪華](https://www.google.com/maps/search/?api=1&query=%E8%B1%AA%E8%8F%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：只有卡片；連接器 `w06` 電梯（未核對）、`w07` 電梯（未核對）、`w08` 通道（未核對）、`w39` 電扶梯（未核對）、`w40` 電扶梯（未核對）
  [Mt.石井スポーツ](https://www.google.com/maps/search/?api=1&query=Mt.%E7%9F%B3%E4%BA%95%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フォーエル](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A9%E3%83%BC%E3%82%A8%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヤトゴルフ](https://www.google.com/maps/search/?api=1&query=%E3%83%A4%E3%83%88%E3%82%B4%E3%83%AB%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器 `w07` 電梯（未核對）、`w40` 電扶梯（未核對）
  [武道具 明倫産業](https://www.google.com/maps/search/?api=1&query=%E6%AD%A6%E9%81%93%E5%85%B7%20%E6%98%8E%E5%80%AB%E7%94%A3%E6%A5%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪駅前第3ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC3%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（16 間）通道：只有卡片；連接器 `c18` 通道（未核對）、`g03` 通道（未核對）、`w09` 電梯（未核對）、`w41` 電扶梯（未核對）
  [Rudy's Israel Bar](https://www.google.com/maps/search/?api=1&query=Rudy%27s%20Israel%20Bar%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ぶどう亭](https://www.google.com/maps/search/?api=1&query=%E3%81%B6%E3%81%A9%E3%81%86%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まきの](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%81%8D%E3%81%AE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サイゼリヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%A4%E3%82%BC%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スパニョラ](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%91%E3%83%8B%E3%83%A7%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラーメンステーション大阪駅前第３ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%B3%E3%82%B9%E3%83%86%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC%EF%BC%93%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ロイヤルエイト](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%82%A4%E3%83%A4%E3%83%AB%E3%82%A8%E3%82%A4%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローマ軒](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%83%9E%E8%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[占い館 アナスタシア](https://www.google.com/maps/search/?api=1&query=%E5%8D%A0%E3%81%84%E9%A4%A8%20%E3%82%A2%E3%83%8A%E3%82%B9%E3%82%BF%E3%82%B7%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大衆居酒屋第３ビルタイガー](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A1%86%E5%B1%85%E9%85%92%E5%B1%8B%E7%AC%AC%EF%BC%93%E3%83%93%E3%83%AB%E3%82%BF%E3%82%A4%E3%82%AC%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新・酒場なじみ野](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E3%83%BB%E9%85%92%E5%A0%B4%E3%81%AA%E3%81%98%E3%81%BF%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[王宮](https://www.google.com/maps/search/?api=1&query=%E7%8E%8B%E5%AE%AE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[遙華](https://www.google.com/maps/search/?api=1&query=%E9%81%99%E8%8F%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[金の華](https://www.google.com/maps/search/?api=1&query=%E9%87%91%E3%81%AE%E8%8F%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[金明飯店](https://www.google.com/maps/search/?api=1&query=%E9%87%91%E6%98%8E%E9%A3%AF%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麟家厨房](https://www.google.com/maps/search/?api=1&query=%E9%BA%9F%E5%AE%B6%E5%8E%A8%E6%88%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（16 間）通道：只有卡片；連接器 `c17` 通道（桌面核對）、`c19` 通道（桌面核對）、`w09` 電梯（未核對）、`w10` 電梯（未核對）、`w41` 電扶梯（未核對）、`w42` 電扶梯（未核對）
  [めん次郎](https://www.google.com/maps/search/?api=1&query=%E3%82%81%E3%82%93%E6%AC%A1%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グリル異人館](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%E7%95%B0%E4%BA%BA%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゲーマーズ](https://www.google.com/maps/search/?api=1&query=%E3%82%B2%E3%83%BC%E3%83%9E%E3%83%BC%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイヤモンドカリー](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%83%A4%E3%83%A2%E3%83%B3%E3%83%89%E3%82%AB%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ホリーズカフェ](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マキシ亭](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%AD%E3%82%B7%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マルリキ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%AB%E3%83%AA%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[吉野家](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E9%87%8E%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪トンテキ](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E3%83%88%E3%83%B3%E3%83%86%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[徳田酒店](https://www.google.com/maps/search/?api=1&query=%E5%BE%B3%E7%94%B0%E9%85%92%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新・酒場なじみ野](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E3%83%BB%E9%85%92%E5%A0%B4%E3%81%AA%E3%81%98%E3%81%BF%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新世界串カツ からさき](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E4%B8%96%E7%95%8C%E4%B8%B2%E3%82%AB%E3%83%84%20%E3%81%8B%E3%82%89%E3%81%95%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[煮干しらーめん玉五郎](https://www.google.com/maps/search/?api=1&query=%E7%85%AE%E5%B9%B2%E3%81%97%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%E7%8E%89%E4%BA%94%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[花狩人](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E7%8B%A9%E4%BA%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[餃子の一品居](https://www.google.com/maps/search/?api=1&query=%E9%A4%83%E5%AD%90%E3%81%AE%E4%B8%80%E5%93%81%E5%B1%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[餃子の王将](https://www.google.com/maps/search/?api=1&query=%E9%A4%83%E5%AD%90%E3%81%AE%E7%8E%8B%E5%B0%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（6 間）通道：只有卡片；連接器 `w10` 電梯（未核對）、`w11` 電梯（未核對）、`w12` 通道（未核對）、`w42` 電扶梯（未核對）、`w43` 電扶梯（未核對）
  [Cloe](https://www.google.com/maps/search/?api=1&query=Cloe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[はるやま](https://www.google.com/maps/search/?api=1&query=%E3%81%AF%E3%82%8B%E3%82%84%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドコモショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%82%B3%E3%83%A2%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ピュアサウンド](https://www.google.com/maps/search/?api=1&query=%E3%83%94%E3%83%A5%E3%82%A2%E3%82%B5%E3%82%A6%E3%83%B3%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[リユース相談本舗 梅田大阪駅前ビル店](https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%83%A6%E3%83%BC%E3%82%B9%E7%9B%B8%E8%AB%87%E6%9C%AC%E8%88%97%20%E6%A2%85%E7%94%B0%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E3%83%93%E3%83%AB%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器 `w11` 電梯（未核對）、`w43` 電扶梯（未核對）
  [ほしよみ堂](https://www.google.com/maps/search/?api=1&query=%E3%81%BB%E3%81%97%E3%82%88%E3%81%BF%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [グランフロント大阪 南館](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E5%A4%A7%E9%98%AA%20%E5%8D%97%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（4 間）通道：只有卡片；連接器 `c32` 通道（未核對）、`v80` 電梯（未核對）
  [ERICK SOUTH](https://www.google.com/maps/search/?api=1&query=ERICK%20SOUTH%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Smith](https://www.google.com/maps/search/?api=1&query=Smith%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グランフロント大阪郵便局](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E5%A4%A7%E9%98%AA%E9%83%B5%E4%BE%BF%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ケユカ](https://www.google.com/maps/search/?api=1&query=%E3%82%B1%E3%83%A6%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：上層通道（1F/2F）；連接器 `v80` 電梯（未核對）、`v81` 電梯（未核對）
  [AUX BACCHANALES](https://www.google.com/maps/search/?api=1&query=AUX%20BACCHANALES%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GARB MONAQUE](https://www.google.com/maps/search/?api=1&query=GARB%20MONAQUE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Søsh The Market Bar](https://www.google.com/maps/search/?api=1&query=S%C3%B8sh%20The%20Market%20Bar%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[bib baR](https://www.google.com/maps/search/?api=1&query=bib%20baR%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（7 間）通道：上層通道（1F/2F）；連接器 `c29` 通道（桌面核對）、`c31` 通道（未核對）、`v81` 電梯（未核對）、`v82` 電梯（未核對）
  [Apple Store](https://www.google.com/maps/search/?api=1&query=Apple%20Store%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Beams House](https://www.google.com/maps/search/?api=1&query=Beams%20House%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Komin Cafe](https://www.google.com/maps/search/?api=1&query=Komin%20Cafe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Qu'il fait bon](https://www.google.com/maps/search/?api=1&query=Qu%27il%20fait%20bon%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TEA ROOM KIKI](https://www.google.com/maps/search/?api=1&query=TEA%20ROOM%20KIKI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[journal standatd luxe](https://www.google.com/maps/search/?api=1&query=journal%20standatd%20luxe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[nano universe](https://www.google.com/maps/search/?api=1&query=nano%20universe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器 `v82` 電梯（未核對）、`v83` 電梯（未核對）
  [SHIPS](https://www.google.com/maps/search/?api=1&query=SHIPS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（3 間）通道：只有卡片；連接器 `v83` 電梯（未核對）、`v84` 電梯（未核對）
  [JINS](https://www.google.com/maps/search/?api=1&query=JINS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PORTER](https://www.google.com/maps/search/?api=1&query=PORTER%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Urban Research Doors](https://www.google.com/maps/search/?api=1&query=Urban%20Research%20Doors%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（7 間）通道：只有卡片；連接器 `v84` 電梯（未核對）、`v85` 電梯（未核對）
  [CW-X](https://www.google.com/maps/search/?api=1&query=CW-X%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CW-X conditioning store](https://www.google.com/maps/search/?api=1&query=CW-X%20conditioning%20store%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Columbia](https://www.google.com/maps/search/?api=1&query=Columbia%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Kappa](https://www.google.com/maps/search/?api=1&query=Kappa%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mont-bell](https://www.google.com/maps/search/?api=1&query=Mont-bell%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[P2 DOG&CAT](https://www.google.com/maps/search/?api=1&query=P2%20DOG%26CAT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Reric](https://www.google.com/maps/search/?api=1&query=Reric%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（4 間）通道：只有卡片；連接器 `v85` 電梯（未核對）、`v86` 電梯（未核對）
  [アリーナショップ大阪](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%AA%E3%83%BC%E3%83%8A%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[紀伊國屋書店](https://www.google.com/maps/search/?api=1&query=%E7%B4%80%E4%BC%8A%E5%9C%8B%E5%B1%8B%E6%9B%B8%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[銀座 伊東屋](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%BA%A7%20%E4%BC%8A%E6%9D%B1%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（2 間）通道：只有卡片；連接器 `v86` 電梯（未核對）
  [アイスモンスター](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%A4%E3%82%B9%E3%83%A2%E3%83%B3%E3%82%B9%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴橋 焼肉 白雲台](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E6%A9%8B%20%E7%84%BC%E8%82%89%20%E7%99%BD%E9%9B%B2%E5%8F%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **11F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [LIXILショールーム大阪](https://www.google.com/maps/search/?api=1&query=LIXIL%E3%82%B7%E3%83%A7%E3%83%BC%E3%83%AB%E3%83%BC%E3%83%A0%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [JPタワー大阪](https://www.google.com/maps/search/?api=1&query=JP%E3%82%BF%E3%83%AF%E3%83%BC%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器 `c24` 通道（未核對）
  [Falette Flowers](https://www.google.com/maps/search/?api=1&query=Falette%20Flowers%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[MIKIMOTO](https://www.google.com/maps/search/?api=1&query=MIKIMOTO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪中央郵便局](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E4%B8%AD%E5%A4%AE%E9%83%B5%E4%BE%BF%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（18 間）通道：只有卡片；連接器 `c25` 通道（未核對）
  [@JP Cafe](https://www.google.com/maps/search/?api=1&query=%40JP%20Cafe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HOKURIKU+](https://www.google.com/maps/search/?api=1&query=HOKURIKU%2B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[akinai大阪](https://www.google.com/maps/search/?api=1&query=akinai%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[あのん CAFE](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%AE%E3%82%93%20CAFE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かごしま屋](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%94%E3%81%97%E3%81%BE%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とさとさ](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%81%95%E3%81%A8%E3%81%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ひろしまIPPIN](https://www.google.com/maps/search/?api=1&query=%E3%81%B2%E3%82%8D%E3%81%97%E3%81%BEIPPIN%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[みやざき館 KONNE](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%82%84%E3%81%96%E3%81%8D%E9%A4%A8%20KONNE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゆったり、まったり ゆあさんぽ](https://www.google.com/maps/search/?api=1&query=%E3%82%86%E3%81%A3%E3%81%9F%E3%82%8A%E3%80%81%E3%81%BE%E3%81%A3%E3%81%9F%E3%82%8A%20%E3%82%86%E3%81%82%E3%81%95%E3%82%93%E3%81%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[クラシキ](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%A9%E3%82%B7%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コメダ珈琲店](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%A1%E3%83%80%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[メイドイントーカイ](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%82%A4%E3%83%89%E3%82%A4%E3%83%B3%E3%83%88%E3%83%BC%E3%82%AB%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三輪山本](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E8%BC%AA%E5%B1%B1%E6%9C%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[兵庫県おみやげ発掘屋](https://www.google.com/maps/search/?api=1&query=%E5%85%B5%E5%BA%AB%E7%9C%8C%E3%81%8A%E3%81%BF%E3%82%84%E3%81%92%E7%99%BA%E6%8E%98%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[出雲しめなわや](https://www.google.com/maps/search/?api=1&query=%E5%87%BA%E9%9B%B2%E3%81%97%E3%82%81%E3%81%AA%E3%82%8F%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北海道うまいもの館](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E6%B5%B7%E9%81%93%E3%81%86%E3%81%BE%E3%81%84%E3%82%82%E3%81%AE%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[巡る徳島・香川+小川生薬](https://www.google.com/maps/search/?api=1&query=%E5%B7%A1%E3%82%8B%E5%BE%B3%E5%B3%B6%E3%83%BB%E9%A6%99%E5%B7%9D%2B%E5%B0%8F%E5%B7%9D%E7%94%9F%E8%96%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[沖縄宝島](https://www.google.com/maps/search/?api=1&query=%E6%B2%96%E7%B8%84%E5%AE%9D%E5%B3%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [ちいかわベーカリー](https://www.google.com/maps/search/?api=1&query=%E3%81%A1%E3%81%84%E3%81%8B%E3%82%8F%E3%83%99%E3%83%BC%E3%82%AB%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カプコンコネクトスペース](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%97%E3%82%B3%E3%83%B3%E3%82%B3%E3%83%8D%E3%82%AF%E3%83%88%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[観音屋](https://www.google.com/maps/search/?api=1&query=%E8%A6%B3%E9%9F%B3%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [杉養蜂園](https://www.google.com/maps/search/?api=1&query=%E6%9D%89%E9%A4%8A%E8%9C%82%E5%9C%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪梅田ツインタワーズ・サウス](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E3%83%84%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%AF%E3%83%BC%E3%82%BA%E3%83%BB%E3%82%B5%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（162 間）通道：地下通道網；連接器 `x07` 電梯（未核對）
  [551蓬莱](https://www.google.com/maps/search/?api=1&query=551%E8%93%AC%E8%8E%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[RF1](https://www.google.com/maps/search/?api=1&query=RF1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[あみだ池大黒](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%BF%E3%81%A0%E6%B1%A0%E5%A4%A7%E9%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[うまかラーメン](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%BE%E3%81%8B%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[えきそば](https://www.google.com/maps/search/?api=1&query=%E3%81%88%E3%81%8D%E3%81%9D%E3%81%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おさかな弁当 富惣](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%95%E3%81%8B%E3%81%AA%E5%BC%81%E5%BD%93%20%E5%AF%8C%E6%83%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[お好み焼 おフクさん](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E5%A5%BD%E3%81%BF%E7%84%BC%20%E3%81%8A%E3%83%95%E3%82%AF%E3%81%95%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かきたねキッチン](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%8D%E3%81%9F%E3%81%AD%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[さかな屋のおかず](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%81%8B%E3%81%AA%E5%B1%8B%E3%81%AE%E3%81%8A%E3%81%8B%E3%81%9A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[さかな屋の寿司](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%81%8B%E3%81%AA%E5%B1%8B%E3%81%AE%E5%AF%BF%E5%8F%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たごさく](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%94%E3%81%95%E3%81%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たねや](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%AD%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たまご丸](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%BE%E3%81%94%E4%B8%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ちきりや](https://www.google.com/maps/search/?api=1&query=%E3%81%A1%E3%81%8D%E3%82%8A%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とらや](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%89%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とり鹿](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%8A%E9%B9%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とり鹿（焼鳥）](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%8A%E9%B9%BF%EF%BC%88%E7%84%BC%E9%B3%A5%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とんかつ まい泉](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%93%E3%81%8B%E3%81%A4%20%E3%81%BE%E3%81%84%E6%B3%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とんかつKYK](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%93%E3%81%8B%E3%81%A4KYK%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ひげ川](https://www.google.com/maps/search/?api=1&query=%E3%81%B2%E3%81%92%E5%B7%9D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まつおか](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%81%A4%E3%81%8A%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まねき](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%81%AD%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まるこし](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%82%8B%E3%81%93%E3%81%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[もぎたて果実ミズノ](https://www.google.com/maps/search/?api=1&query=%E3%82%82%E3%81%8E%E3%81%9F%E3%81%A6%E6%9E%9C%E5%AE%9F%E3%83%9F%E3%82%BA%E3%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[わらびの里](https://www.google.com/maps/search/?api=1&query=%E3%82%8F%E3%82%89%E3%81%B3%E3%81%AE%E9%87%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アイズデリ（伊藤ハム）](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%A4%E3%82%BA%E3%83%87%E3%83%AA%EF%BC%88%E4%BC%8A%E8%97%A4%E3%83%8F%E3%83%A0%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アジアジ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%B8%E3%82%A2%E3%82%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンテノール](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%86%E3%83%8E%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンファン](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%95%E3%82%A1%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[イーション](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[エグジー](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%82%B0%E3%82%B8%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[エッグデリ 玉子丸](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%83%83%E3%82%B0%E3%83%87%E3%83%AA%20%E7%8E%89%E5%AD%90%E4%B8%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カスタ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%82%B9%E3%82%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カドヤ食堂](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%89%E3%83%A4%E9%A3%9F%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カレーのくち](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%AC%E3%83%BC%E3%81%AE%E3%81%8F%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カンナムデリ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%B3%E3%83%8A%E3%83%A0%E3%83%87%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ガトーフェスタハラダ](https://www.google.com/maps/search/?api=1&query=%E3%82%AC%E3%83%88%E3%83%BC%E3%83%95%E3%82%A7%E3%82%B9%E3%82%BF%E3%83%8F%E3%83%A9%E3%83%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[キッチン玄三庵](https://www.google.com/maps/search/?api=1&query=%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%E7%8E%84%E4%B8%89%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[キャラメリオン](https://www.google.com/maps/search/?api=1&query=%E3%82%AD%E3%83%A3%E3%83%A9%E3%83%A1%E3%83%AA%E3%82%AA%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[クラシカ](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%A9%E3%82%B7%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[クラブハリエ](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%A9%E3%83%96%E3%83%8F%E3%83%AA%E3%82%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ケーニヒスクローネ](https://www.google.com/maps/search/?api=1&query=%E3%82%B1%E3%83%BC%E3%83%8B%E3%83%92%E3%82%B9%E3%82%AF%E3%83%AD%E3%83%BC%E3%83%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コロッケのいろは](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%AD%E3%83%83%E3%82%B1%E3%81%AE%E3%81%84%E3%82%8D%E3%81%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コンビニデリカ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%B3%E3%83%93%E3%83%8B%E3%83%87%E3%83%AA%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゴディバ](https://www.google.com/maps/search/?api=1&query=%E3%82%B4%E3%83%87%E3%82%A3%E3%83%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゴンチャロフ](https://www.google.com/maps/search/?api=1&query=%E3%82%B4%E3%83%B3%E3%83%81%E3%83%A3%E3%83%AD%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サザエ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%B6%E3%82%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サブリナ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%83%AA%E3%83%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サブレヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%83%AC%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[シーキューブ](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%83%BC%E3%82%AD%E3%83%A5%E3%83%BC%E3%83%96%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スリーピーエム](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%AA%E3%83%BC%E3%83%94%E3%83%BC%E3%82%A8%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイヤ製パン（サンドイッチ）](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%83%A4%E8%A3%BD%E3%83%91%E3%83%B3%EF%BC%88%E3%82%B5%E3%83%B3%E3%83%89%E3%82%A4%E3%83%83%E3%83%81%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チェディルアン](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%82%A7%E3%83%87%E3%82%A3%E3%83%AB%E3%82%A2%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チキンファームデリ＋](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%82%AD%E3%83%B3%E3%83%95%E3%82%A1%E3%83%BC%E3%83%A0%E3%83%87%E3%83%AA%EF%BC%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チーズハウス](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%83%BC%E3%82%BA%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドローリー](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%AD%E3%83%BC%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドンク](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%B3%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ニューミュンヘン](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%A5%E3%83%BC%E3%83%9F%E3%83%A5%E3%83%B3%E3%83%98%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハナフル](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%8A%E3%83%95%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハマヤコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%9E%E3%83%A4%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[バニ](https://www.google.com/maps/search/?api=1&query=%E3%83%90%E3%83%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[パントリー](https://www.google.com/maps/search/?api=1&query=%E3%83%91%E3%83%B3%E3%83%88%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビー！サンドイッチ](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%83%BC%EF%BC%81%E3%82%B5%E3%83%B3%E3%83%89%E3%82%A4%E3%83%83%E3%83%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ピスタチオマニア](https://www.google.com/maps/search/?api=1&query=%E3%83%94%E3%82%B9%E3%82%BF%E3%83%81%E3%82%AA%E3%83%9E%E3%83%8B%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フラネル](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%A9%E3%83%8D%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フリュテリーカノン](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%AA%E3%83%A5%E3%83%86%E3%83%AA%E3%83%BC%E3%82%AB%E3%83%8E%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ブリュレメリゼメルチー](https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%AA%E3%83%A5%E3%83%AC%E3%83%A1%E3%83%AA%E3%82%BC%E3%83%A1%E3%83%AB%E3%83%81%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ホルンマイヤーファインコスト](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%83%AB%E3%83%B3%E3%83%9E%E3%82%A4%E3%83%A4%E3%83%BC%E3%83%95%E3%82%A1%E3%82%A4%E3%83%B3%E3%82%B3%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ホンミドウ](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%83%B3%E3%83%9F%E3%83%89%E3%82%A6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ポール](https://www.google.com/maps/search/?api=1&query=%E3%83%9D%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ミニワン](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%83%8B%E3%83%AF%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ミヤコ](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%83%A4%E3%82%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ムカシン](https://www.google.com/maps/search/?api=1&query=%E3%83%A0%E3%82%AB%E3%82%B7%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[メゾンプラリネ](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%82%BE%E3%83%B3%E3%83%97%E3%83%A9%E3%83%AA%E3%83%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[メリーチョコレート](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%83%AA%E3%83%BC%E3%83%81%E3%83%A7%E3%82%B3%E3%83%AC%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モギタテ（ジューススタンド）](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%82%AE%E3%82%BF%E3%83%86%EF%BC%88%E3%82%B8%E3%83%A5%E3%83%BC%E3%82%B9%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%89%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モロゾフエクラ](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%AD%E3%82%BE%E3%83%95%E3%82%A8%E3%82%AF%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モンロワール](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%B3%E3%83%AD%E3%83%AF%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユーハイム](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%BC%E3%83%8F%E3%82%A4%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラベイユ](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%99%E3%82%A4%E3%83%A6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラ・スール](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BB%E3%82%B9%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラ・メゾン白金グラン](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BB%E3%83%A1%E3%82%BE%E3%83%B3%E7%99%BD%E9%87%91%E3%82%B0%E3%83%A9%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ル ビアン](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%20%E3%83%93%E3%82%A2%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ルピシア](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%83%94%E3%82%B7%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ル・ピノー](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%83%BB%E3%83%94%E3%83%8E%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ロートレシピ](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%83%88%E3%83%AC%E3%82%B7%E3%83%94%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヴィタメール](https://www.google.com/maps/search/?api=1&query=%E3%83%B4%E3%82%A3%E3%82%BF%E3%83%A1%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[上海デリ](https://www.google.com/maps/search/?api=1&query=%E4%B8%8A%E6%B5%B7%E3%83%87%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[下鴨茶寮](https://www.google.com/maps/search/?api=1&query=%E4%B8%8B%E9%B4%A8%E8%8C%B6%E5%AF%AE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[串あげ からしな](https://www.google.com/maps/search/?api=1&query=%E4%B8%B2%E3%81%82%E3%81%92%20%E3%81%8B%E3%82%89%E3%81%97%E3%81%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[今川製菓](https://www.google.com/maps/search/?api=1&query=%E4%BB%8A%E5%B7%9D%E8%A3%BD%E8%8F%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[伊藤園](https://www.google.com/maps/search/?api=1&query=%E4%BC%8A%E8%97%A4%E5%9C%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[伍魚福](https://www.google.com/maps/search/?api=1&query=%E4%BC%8D%E9%AD%9A%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[健康食品（AFC Lab.）](https://www.google.com/maps/search/?api=1&query=%E5%81%A5%E5%BA%B7%E9%A3%9F%E5%93%81%EF%BC%88AFC%20Lab.%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[元祖ちょぼ焼き本舗](https://www.google.com/maps/search/?api=1&query=%E5%85%83%E7%A5%96%E3%81%A1%E3%82%87%E3%81%BC%E7%84%BC%E3%81%8D%E6%9C%AC%E8%88%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[千鳥屋宗家](https://www.google.com/maps/search/?api=1&query=%E5%8D%83%E9%B3%A5%E5%B1%8B%E5%AE%97%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[古市庵](https://www.google.com/maps/search/?api=1&query=%E5%8F%A4%E5%B8%82%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[四万十ドラマ](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E4%B8%87%E5%8D%81%E3%83%89%E3%83%A9%E3%83%9E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[坂角総本舖](https://www.google.com/maps/search/?api=1&query=%E5%9D%82%E8%A7%92%E7%B7%8F%E6%9C%AC%E8%88%96%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[塩干ささ木](https://www.google.com/maps/search/?api=1&query=%E5%A1%A9%E5%B9%B2%E3%81%95%E3%81%95%E6%9C%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大井肉店](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E4%BA%95%E8%82%89%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大寅](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%AF%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大清金田商店](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E6%B8%85%E9%87%91%E7%94%B0%E5%95%86%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪本場 中央市場 藤味](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%9C%AC%E5%A0%B4%20%E4%B8%AD%E5%A4%AE%E5%B8%82%E5%A0%B4%20%E8%97%A4%E5%91%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪胡椒餅](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E8%83%A1%E6%A4%92%E9%A4%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[天ぷらの山](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E3%81%B7%E3%82%89%E3%81%AE%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[太陽ノ塔 洋菓子店](https://www.google.com/maps/search/?api=1&query=%E5%A4%AA%E9%99%BD%E3%83%8E%E5%A1%94%20%E6%B4%8B%E8%8F%93%E5%AD%90%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[宗家 源吉兆庵](https://www.google.com/maps/search/?api=1&query=%E5%AE%97%E5%AE%B6%20%E6%BA%90%E5%90%89%E5%85%86%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[寿司 魚がし日本一](https://www.google.com/maps/search/?api=1&query=%E5%AF%BF%E5%8F%B8%20%E9%AD%9A%E3%81%8C%E3%81%97%E6%97%A5%E6%9C%AC%E4%B8%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[小倉屋山本](https://www.google.com/maps/search/?api=1&query=%E5%B0%8F%E5%80%89%E5%B1%8B%E5%B1%B1%E6%9C%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[小倉山荘](https://www.google.com/maps/search/?api=1&query=%E5%B0%8F%E5%80%89%E5%B1%B1%E8%8D%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[山本山](https://www.google.com/maps/search/?api=1&query=%E5%B1%B1%E6%9C%AC%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[山本海苔店](https://www.google.com/maps/search/?api=1&query=%E5%B1%B1%E6%9C%AC%E6%B5%B7%E8%8B%94%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[川勝總本家](https://www.google.com/maps/search/?api=1&query=%E5%B7%9D%E5%8B%9D%E7%B8%BD%E6%9C%AC%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[平宗](https://www.google.com/maps/search/?api=1&query=%E5%B9%B3%E5%AE%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[御座候](https://www.google.com/maps/search/?api=1&query=%E5%BE%A1%E5%BA%A7%E5%80%99%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[文の助茶屋](https://www.google.com/maps/search/?api=1&query=%E6%96%87%E3%81%AE%E5%8A%A9%E8%8C%B6%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新生公司](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E7%94%9F%E5%85%AC%E5%8F%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[日本のさらだ いとはん](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E6%9C%AC%E3%81%AE%E3%81%95%E3%82%89%E3%81%A0%20%E3%81%84%E3%81%A8%E3%81%AF%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[明石焼きの店 たこ食堂 ふじたま](https://www.google.com/maps/search/?api=1&query=%E6%98%8E%E7%9F%B3%E7%84%BC%E3%81%8D%E3%81%AE%E5%BA%97%20%E3%81%9F%E3%81%93%E9%A3%9F%E5%A0%82%20%E3%81%B5%E3%81%98%E3%81%9F%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[本髙砂屋](https://www.google.com/maps/search/?api=1&query=%E6%9C%AC%E9%AB%99%E7%A0%82%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[柿安ダイニング](https://www.google.com/maps/search/?api=1&query=%E6%9F%BF%E5%AE%89%E3%83%80%E3%82%A4%E3%83%8B%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[桂新堂](https://www.google.com/maps/search/?api=1&query=%E6%A1%82%E6%96%B0%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅の花 雫](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E3%81%AE%E8%8A%B1%20%E9%9B%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[民生炒飯](https://www.google.com/maps/search/?api=1&query=%E6%B0%91%E7%94%9F%E7%82%92%E9%A3%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[海鮮丼の駅前](https://www.google.com/maps/search/?api=1&query=%E6%B5%B7%E9%AE%AE%E4%B8%BC%E3%81%AE%E9%A7%85%E5%89%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[淡路屋](https://www.google.com/maps/search/?api=1&query=%E6%B7%A1%E8%B7%AF%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[点天](https://www.google.com/maps/search/?api=1&query=%E7%82%B9%E5%A4%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[焼きスパ ローマ軒](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E3%81%8D%E3%82%B9%E3%83%91%20%E3%83%AD%E3%83%BC%E3%83%9E%E8%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[牛ノ福・鶏笑](https://www.google.com/maps/search/?api=1&query=%E7%89%9B%E3%83%8E%E7%A6%8F%E3%83%BB%E9%B6%8F%E7%AC%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[牛角焼肉食堂＆ホルモン酒場](https://www.google.com/maps/search/?api=1&query=%E7%89%9B%E8%A7%92%E7%84%BC%E8%82%89%E9%A3%9F%E5%A0%82%EF%BC%86%E3%83%9B%E3%83%AB%E3%83%A2%E3%83%B3%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[発酵デリカテッセン](https://www.google.com/maps/search/?api=1&query=%E7%99%BA%E9%85%B5%E3%83%87%E3%83%AA%E3%82%AB%E3%83%86%E3%83%83%E3%82%BB%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[神戸コロッケ](https://www.google.com/maps/search/?api=1&query=%E7%A5%9E%E6%88%B8%E3%82%B3%E3%83%AD%E3%83%83%E3%82%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[福壽堂秀信](https://www.google.com/maps/search/?api=1&query=%E7%A6%8F%E5%A3%BD%E5%A0%82%E7%A7%80%E4%BF%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[空心](https://www.google.com/maps/search/?api=1&query=%E7%A9%BA%E5%BF%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[練りもんや㐂多](https://www.google.com/maps/search/?api=1&query=%E7%B7%B4%E3%82%8A%E3%82%82%E3%82%93%E3%82%84%E3%90%82%E5%A4%9A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[美噌元](https://www.google.com/maps/search/?api=1&query=%E7%BE%8E%E5%99%8C%E5%85%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[肉の匠いとう](https://www.google.com/maps/search/?api=1&query=%E8%82%89%E3%81%AE%E5%8C%A0%E3%81%84%E3%81%A8%E3%81%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[花ラングガーデン](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E3%83%A9%E3%83%B3%E3%82%B0%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[菓匠三全](https://www.google.com/maps/search/?api=1&query=%E8%8F%93%E5%8C%A0%E4%B8%89%E5%85%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[菓心 小望月](https://www.google.com/maps/search/?api=1&query=%E8%8F%93%E5%BF%83%20%E5%B0%8F%E6%9C%9B%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[虎屋ういろ](https://www.google.com/maps/search/?api=1&query=%E8%99%8E%E5%B1%8B%E3%81%86%E3%81%84%E3%82%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[融合](https://www.google.com/maps/search/?api=1&query=%E8%9E%8D%E5%90%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[西勝青果](https://www.google.com/maps/search/?api=1&query=%E8%A5%BF%E5%8B%9D%E9%9D%92%E6%9E%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豆狸](https://www.google.com/maps/search/?api=1&query=%E8%B1%86%E7%8B%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豆腐と麺 こし田](https://www.google.com/maps/search/?api=1&query=%E8%B1%86%E8%85%90%E3%81%A8%E9%BA%BA%20%E3%81%93%E3%81%97%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豆藤](https://www.google.com/maps/search/?api=1&query=%E8%B1%86%E8%97%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[象印銀白おにぎり](https://www.google.com/maps/search/?api=1&query=%E8%B1%A1%E5%8D%B0%E9%8A%80%E7%99%BD%E3%81%8A%E3%81%AB%E3%81%8E%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[赤坂柿山](https://www.google.com/maps/search/?api=1&query=%E8%B5%A4%E5%9D%82%E6%9F%BF%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[赤福](https://www.google.com/maps/search/?api=1&query=%E8%B5%A4%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[越前海鮮倶楽部](https://www.google.com/maps/search/?api=1&query=%E8%B6%8A%E5%89%8D%E6%B5%B7%E9%AE%AE%E5%80%B6%E6%A5%BD%E9%83%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[遊心亭](https://www.google.com/maps/search/?api=1&query=%E9%81%8A%E5%BF%83%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[都松庵](https://www.google.com/maps/search/?api=1&query=%E9%83%BD%E6%9D%BE%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[阪神ビールスタンド](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E3%83%93%E3%83%BC%E3%83%AB%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[阪神名物いか焼き](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E5%90%8D%E7%89%A9%E3%81%84%E3%81%8B%E7%84%BC%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[阪神髭定](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E9%AB%AD%E5%AE%9A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[阿波屋（梅干・味噌）](https://www.google.com/maps/search/?api=1&query=%E9%98%BF%E6%B3%A2%E5%B1%8B%EF%BC%88%E6%A2%85%E5%B9%B2%E3%83%BB%E5%91%B3%E5%99%8C%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[養老軒](https://www.google.com/maps/search/?api=1&query=%E9%A4%8A%E8%80%81%E8%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚くみ](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%E3%81%8F%E3%81%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚伊](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%E4%BC%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴屋八幡](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E5%B1%8B%E5%85%AB%E5%B9%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴屋𠮷信](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E5%B1%8B%F0%A0%AE%B7%E4%BF%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（3 間）通道：上層通道（1F/2F）；連接器 `x07` 電梯（未核對）、`x08` 電梯（未核對）
  [S・Fle'](https://www.google.com/maps/search/?api=1&query=S%E3%83%BBFle%27%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[シェイクシャック](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%82%A7%E3%82%A4%E3%82%AF%E3%82%B7%E3%83%A3%E3%83%83%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タシロ コーヒー ロースターズ](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%82%B7%E3%83%AD%20%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E3%83%AD%E3%83%BC%E3%82%B9%E3%82%BF%E3%83%BC%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（0 間）通道：上層通道（1F/2F）；連接器 `x06` 電梯（未核對）、`x08` 電梯（未核對）
  （沒有店）
- **3F**（1 間）通道：只有卡片；連接器 `x06` 電梯（未核對）、`x09` 電梯（未核對）
  [コスメキッチンアダプテーション](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B9%E3%83%A1%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%E3%82%A2%E3%83%80%E3%83%97%E3%83%86%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（2 間）通道：只有卡片；連接器 `x09` 電梯（未核對）、`x10` 電梯（未核對）
  [Biople by CosmeKitchen](https://www.google.com/maps/search/?api=1&query=Biople%20by%20CosmeKitchen%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フルーツ](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%AB%E3%83%BC%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器 `x10` 電梯（未核對）、`x11` 電梯（未核對）
  [カフェ モロゾフ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%95%E3%82%A7%20%E3%83%A2%E3%83%AD%E3%82%BE%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（2 間）通道：只有卡片；連接器 `x11` 電梯（未核對）、`x12` 電梯（未核對）
  [マザームーンカフェ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%B6%E3%83%BC%E3%83%A0%E3%83%BC%E3%83%B3%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅田ロフト](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%83%AD%E3%83%95%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（5 間）通道：只有卡片；連接器 `x12` 電梯（未核對）、`x13` 電梯（未核對）
  [アフタヌーンティーリビング](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%95%E3%82%BF%E3%83%8C%E3%83%BC%E3%83%B3%E3%83%86%E3%82%A3%E3%83%BC%E3%83%AA%E3%83%93%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アフタヌーンティー・ティールーム](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%95%E3%82%BF%E3%83%8C%E3%83%BC%E3%83%B3%E3%83%86%E3%82%A3%E3%83%BC%E3%83%BB%E3%83%86%E3%82%A3%E3%83%BC%E3%83%AB%E3%83%BC%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[喫茶館 英國屋倶楽部](https://www.google.com/maps/search/?api=1&query=%E5%96%AB%E8%8C%B6%E9%A4%A8%20%E8%8B%B1%E5%9C%8B%E5%B1%8B%E5%80%B6%E6%A5%BD%E9%83%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[無印良品](https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[生活の木](https://www.google.com/maps/search/?api=1&query=%E7%94%9F%E6%B4%BB%E3%81%AE%E6%9C%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（1 間）通道：只有卡片；連接器 `x13` 電梯（未核對）
  [スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪駅前第4ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（6 間）通道：只有卡片；連接器 `c18` 通道（未核對）、`g04` 通道（桌面核對）、`c36` 樓梯（未核對）、`w13` 電梯（未核對）、`w44` 電扶梯（未核對）
  [グリル欧風軒](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%E6%AC%A7%E9%A2%A8%E8%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[煮干しらーめん 玉五郎](https://www.google.com/maps/search/?api=1&query=%E7%85%AE%E5%B9%B2%E3%81%97%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%20%E7%8E%89%E4%BA%94%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[玉五郎](https://www.google.com/maps/search/?api=1&query=%E7%8E%89%E4%BA%94%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（4 間）通道：只有卡片；連接器 `c17` 通道（桌面核對）、`g05` 通道（桌面核對）、`w13` 電梯（未核對）、`w14` 電梯（未核對）、`w44` 電扶梯（未核對）、`w45` 電扶梯（未核對）
  [The Second Room Cafe / Vegan & Glutenfree Osaka](https://www.google.com/maps/search/?api=1&query=The%20Second%20Room%20Cafe%20/%20Vegan%20%26%20Glutenfree%20Osaka%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[あかマル](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%8B%E3%83%9E%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラーメンステーション大阪駅前第4ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%B3%E3%82%B9%E3%83%86%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[丸亀製麺](https://www.google.com/maps/search/?api=1&query=%E4%B8%B8%E4%BA%80%E8%A3%BD%E9%BA%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（2 間）通道：只有卡片；連接器 `w14` 電梯（未核對）、`w15` 電梯（未核對）、`w16` 通道（未核對）、`w45` 電扶梯（未核對）、`w46` 電扶梯（未核對）
  [みずほ銀行](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%81%9A%E3%81%BB%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪サンセイ](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E3%82%B5%E3%83%B3%E3%82%BB%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器 `w15` 電梯（未核對）、`w46` 電扶梯（未核對）
  [クロサワバイオリン](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%AD%E3%82%B5%E3%83%AF%E3%83%90%E3%82%A4%E3%82%AA%E3%83%AA%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [サウスゲートビルディング](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%A6%E3%82%B9%E3%82%B2%E3%83%BC%E3%83%88%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [つるとんたん](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%82%8B%E3%81%A8%E3%82%93%E3%81%9F%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：上層通道（1F/2F）；連接器 `v50` 電梯（未核對）、`v51` 電梯（未核對）
  [cafe de Clever](https://www.google.com/maps/search/?api=1&query=cafe%20de%20Clever%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：上層通道（1F/2F）；連接器 `c25` 通道（未核對）、`v51` 電梯（未核對）、`v52` 電梯（未核對）
  [Gucci](https://www.google.com/maps/search/?api=1&query=Gucci%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ハーブス](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%96%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **13F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [トミカ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%83%9F%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ニンテンドーオオサカ](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%B3%E3%83%86%E3%83%B3%E3%83%89%E3%83%BC%E3%82%AA%E3%82%AA%E3%82%B5%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユニクロ](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%8B%E3%82%AF%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **14F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ポケモンセンター](https://www.google.com/maps/search/?api=1&query=%E3%83%9D%E3%82%B1%E3%83%A2%E3%83%B3%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **16F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [サンマルク](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%9E%E3%83%AB%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[四六時中](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E5%85%AD%E6%99%82%E4%B8%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田楽天地ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E6%A5%BD%E5%A4%A9%E5%9C%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サイゼリヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%A4%E3%82%BC%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（7 間）通道：只有卡片；連接器：這層沒有區塊
  [HIGHBALLBAR梅田楽天地 1923](https://www.google.com/maps/search/?api=1&query=HIGHBALLBAR%E6%A2%85%E7%94%B0%E6%A5%BD%E5%A4%A9%E5%9C%B0%201923%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Hide Away](https://www.google.com/maps/search/?api=1&query=Hide%20Away%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PRONTO](https://www.google.com/maps/search/?api=1&query=PRONTO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かふぇ ぷりんす](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%B5%E3%81%87%20%E3%81%B7%E3%82%8A%E3%82%93%E3%81%99%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とんかつ 小ばやし](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%93%E3%81%8B%E3%81%A4%20%E5%B0%8F%E3%81%B0%E3%82%84%E3%81%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[油そば きりん寺](https://www.google.com/maps/search/?api=1&query=%E6%B2%B9%E3%81%9D%E3%81%B0%20%E3%81%8D%E3%82%8A%E3%82%93%E5%AF%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[粉もん太郎](https://www.google.com/maps/search/?api=1&query=%E7%B2%89%E3%82%82%E3%82%93%E5%A4%AA%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Sweets Paradise](https://www.google.com/maps/search/?api=1&query=Sweets%20Paradise%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [HEP FIVE](https://www.google.com/maps/search/?api=1&query=HEP%20FIVE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器 `g08` 通道（推測）、`w20` 電梯（推測）
  [ORiental TRaffic](https://www.google.com/maps/search/?api=1&query=ORiental%20TRaffic%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：只有卡片；連接器 `w20` 電梯（推測）、`w21` 電梯（推測）、`w35` 通道（未核對）
  [Yama Chan](https://www.google.com/maps/search/?api=1&query=Yama%20Chan%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[niko and ...](https://www.google.com/maps/search/?api=1&query=niko%20and%20...%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビームス](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%83%BC%E3%83%A0%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[道頓堀くくる](https://www.google.com/maps/search/?api=1&query=%E9%81%93%E9%A0%93%E5%A0%80%E3%81%8F%E3%81%8F%E3%82%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器 `w21` 電梯（推測）、`w22` 電梯（推測）
  [スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器 `w22` 電梯（推測）、`w23` 電梯（推測）
  [semanticdesign](https://www.google.com/maps/search/?api=1&query=semanticdesign%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器 `w23` 電梯（推測）、`w24` 電梯（推測）
  [ジャンプショップ](https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%97%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（1 間）通道：只有卡片；連接器 `w24` 電梯（推測）
  [スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪梅田ツインタワーズ・ノース](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E3%83%84%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%AF%E3%83%BC%E3%82%BA%E3%83%BB%E3%83%8E%E3%83%BC%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ルピシア](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%83%94%E3%82%B7%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（144 間）通道：地下通道網；連接器：這層沒有區塊
  [551蓬莱](https://www.google.com/maps/search/?api=1&query=551%E8%93%AC%E8%8E%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CASANEO（カサネオ）](https://www.google.com/maps/search/?api=1&query=CASANEO%EF%BC%88%E3%82%AB%E3%82%B5%E3%83%8D%E3%82%AA%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[R.L ワッフルケーキ](https://www.google.com/maps/search/?api=1&query=R.L%20%E3%83%AF%E3%83%83%E3%83%95%E3%83%AB%E3%82%B1%E3%83%BC%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[RF1](https://www.google.com/maps/search/?api=1&query=RF1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[いとはん](https://www.google.com/maps/search/?api=1&query=%E3%81%84%E3%81%A8%E3%81%AF%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おこわ田吾作](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%93%E3%82%8F%E7%94%B0%E5%90%BE%E4%BD%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おさつどきっ](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%95%E3%81%A4%E3%81%A9%E3%81%8D%E3%81%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かつくら](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%A4%E3%81%8F%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[くら吉](https://www.google.com/maps/search/?api=1&query=%E3%81%8F%E3%82%89%E5%90%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[すし萬](https://www.google.com/maps/search/?api=1&query=%E3%81%99%E3%81%97%E8%90%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たねや](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%AD%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たねや茶屋](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%AD%E3%82%84%E8%8C%B6%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とらや](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%89%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とり山卯吉](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%8A%E5%B1%B1%E5%8D%AF%E5%90%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[なだ万](https://www.google.com/maps/search/?api=1&query=%E3%81%AA%E3%81%A0%E4%B8%87%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ねんりん家](https://www.google.com/maps/search/?api=1&query=%E3%81%AD%E3%82%93%E3%82%8A%E3%82%93%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ふくのたね](https://www.google.com/maps/search/?api=1&query=%E3%81%B5%E3%81%8F%E3%81%AE%E3%81%9F%E3%81%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まつおか](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%81%A4%E3%81%8A%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まめ新](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%82%81%E6%96%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[やきとり鳥芳](https://www.google.com/maps/search/?api=1&query=%E3%82%84%E3%81%8D%E3%81%A8%E3%82%8A%E9%B3%A5%E8%8A%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アイズデリ（伊藤ハム）](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%A4%E3%82%BA%E3%83%87%E3%83%AA%EF%BC%88%E4%BC%8A%E8%97%A4%E3%83%8F%E3%83%A0%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アトリエうかい サンティール](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%88%E3%83%AA%E3%82%A8%E3%81%86%E3%81%8B%E3%81%84%20%E3%82%B5%E3%83%B3%E3%83%86%E3%82%A3%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンティカイタリアーナ（チーズ＆生ハム）](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%86%E3%82%A3%E3%82%AB%E3%82%A4%E3%82%BF%E3%83%AA%E3%82%A2%E3%83%BC%E3%83%8A%EF%BC%88%E3%83%81%E3%83%BC%E3%82%BA%EF%BC%86%E7%94%9F%E3%83%8F%E3%83%A0%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンデルセン](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%87%E3%83%AB%E3%82%BB%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンドグーテ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%89%E3%82%B0%E3%83%BC%E3%83%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アンリ・シャルパンティエ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%B3%E3%83%AA%E3%83%BB%E3%82%B7%E3%83%A3%E3%83%AB%E3%83%91%E3%83%B3%E3%83%86%E3%82%A3%E3%82%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ア・ラ・カンパーニュ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%BB%E3%83%A9%E3%83%BB%E3%82%AB%E3%83%B3%E3%83%91%E3%83%BC%E3%83%8B%E3%83%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カゴメ グリーンズ キャッチ ザ レインボー](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%82%B4%E3%83%A1%20%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%BA%20%E3%82%AD%E3%83%A3%E3%83%83%E3%83%81%20%E3%82%B6%20%E3%83%AC%E3%82%A4%E3%83%B3%E3%83%9C%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カフェタナカ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%95%E3%82%A7%E3%82%BF%E3%83%8A%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[カレーパンノヒ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%AC%E3%83%BC%E3%83%91%E3%83%B3%E3%83%8E%E3%83%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ガストロノミ](https://www.google.com/maps/search/?api=1&query=%E3%82%AC%E3%82%B9%E3%83%88%E3%83%AD%E3%83%8E%E3%83%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グッド ニュース グリーナブル](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%83%E3%83%89%20%E3%83%8B%E3%83%A5%E3%83%BC%E3%82%B9%20%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%8A%E3%83%96%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グラマシーニューヨーク](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%9E%E3%82%B7%E3%83%BC%E3%83%8B%E3%83%A5%E3%83%BC%E3%83%A8%E3%83%BC%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グラモウディーズ](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%A2%E3%82%A6%E3%83%87%E3%82%A3%E3%83%BC%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グランカルビー](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%A9%E3%83%B3%E3%82%AB%E3%83%AB%E3%83%93%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ケントハウス](https://www.google.com/maps/search/?api=1&query=%E3%82%B1%E3%83%B3%E3%83%88%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コメマリ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%A1%E3%83%9E%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コロッケのいろは](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%AD%E3%83%83%E3%82%B1%E3%81%AE%E3%81%84%E3%82%8D%E3%81%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コロロ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%AD%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コーヒーギャラリーヒロ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%AE%E3%83%A3%E3%83%A9%E3%83%AA%E3%83%BC%E3%83%92%E3%83%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゴディバ](https://www.google.com/maps/search/?api=1&query=%E3%82%B4%E3%83%87%E3%82%A3%E3%83%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゴンチャロフ](https://www.google.com/maps/search/?api=1&query=%E3%82%B4%E3%83%B3%E3%83%81%E3%83%A3%E3%83%AD%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サラパラ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%A9%E3%83%91%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サントノーレ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%88%E3%83%8E%E3%83%BC%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ザ・キャラメルクラウン](https://www.google.com/maps/search/?api=1&query=%E3%82%B6%E3%83%BB%E3%82%AD%E3%83%A3%E3%83%A9%E3%83%A1%E3%83%AB%E3%82%AF%E3%83%A9%E3%82%A6%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ザ・テイラー](https://www.google.com/maps/search/?api=1&query=%E3%82%B6%E3%83%BB%E3%83%86%E3%82%A4%E3%83%A9%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[シュガーバターの木](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%83%A5%E3%82%AC%E3%83%BC%E3%83%90%E3%82%BF%E3%83%BC%E3%81%AE%E6%9C%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[シーキューブ](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%83%BC%E3%82%AD%E3%83%A5%E3%83%BC%E3%83%96%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ジーズメニュー](https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%BC%E3%82%BA%E3%83%A1%E3%83%8B%E3%83%A5%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スープストックトーキョー](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%BC%E3%83%97%E3%82%B9%E3%83%88%E3%83%83%E3%82%AF%E3%83%88%E3%83%BC%E3%82%AD%E3%83%A7%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タネビッツ](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%8D%E3%83%93%E3%83%83%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タルティン](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AB%E3%83%86%E3%82%A3%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チキンデリ トリヨシ](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%82%AD%E3%83%B3%E3%83%87%E3%83%AA%20%E3%83%88%E3%83%AA%E3%83%A8%E3%82%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チューリップローズ](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%83%A5%E3%83%BC%E3%83%AA%E3%83%83%E3%83%97%E3%83%AD%E3%83%BC%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[チーズガーデン](https://www.google.com/maps/search/?api=1&query=%E3%83%81%E3%83%BC%E3%82%BA%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[デニッシュハート](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%83%8B%E3%83%83%E3%82%B7%E3%83%A5%E3%83%8F%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[デメル](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%83%A1%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トアロード･デリカテッセン](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A2%E3%83%AD%E3%83%BC%E3%83%89%EF%BD%A5%E3%83%87%E3%83%AA%E3%82%AB%E3%83%86%E3%83%83%E3%82%BB%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ネスプレッソ](https://www.google.com/maps/search/?api=1&query=%E3%83%8D%E3%82%B9%E3%83%97%E3%83%AC%E3%83%83%E3%82%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハッチ](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%83%E3%83%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ハッピーターンズ](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%83%E3%83%94%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%B3%E3%82%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[バトンドール](https://www.google.com/maps/search/?api=1&query=%E3%83%90%E3%83%88%E3%83%B3%E3%83%89%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[バビ](https://www.google.com/maps/search/?api=1&query=%E3%83%90%E3%83%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[パリヤ](https://www.google.com/maps/search/?api=1&query=%E3%83%91%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヒビカ](https://www.google.com/maps/search/?api=1&query=%E3%83%92%E3%83%93%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビスキュイテリエ ブルトンヌ](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%82%B9%E3%82%AD%E3%83%A5%E3%82%A4%E3%83%86%E3%83%AA%E3%82%A8%20%E3%83%96%E3%83%AB%E3%83%88%E3%83%B3%E3%83%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フォション](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A9%E3%82%B7%E3%83%A7%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フリュテリー果坊](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%AA%E3%83%A5%E3%83%86%E3%83%AA%E3%83%BC%E6%9E%9C%E5%9D%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フーシェ](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%BC%E3%82%B7%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ブールミッシュ](https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%BC%E3%83%AB%E3%83%9F%E3%83%83%E3%82%B7%E3%83%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ベルアメール](https://www.google.com/maps/search/?api=1&query=%E3%83%99%E3%83%AB%E3%82%A2%E3%83%A1%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マサヒコ オズミ パリ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%B5%E3%83%92%E3%82%B3%20%E3%82%AA%E3%82%BA%E3%83%9F%20%E3%83%91%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マツサカビーフワッツ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%84%E3%82%B5%E3%82%AB%E3%83%93%E3%83%BC%E3%83%95%E3%83%AF%E3%83%83%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[マリアージュ フレール](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%AA%E3%82%A2%E3%83%BC%E3%82%B8%E3%83%A5%20%E3%83%95%E3%83%AC%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ムレスナティーハウス](https://www.google.com/maps/search/?api=1&query=%E3%83%A0%E3%83%AC%E3%82%B9%E3%83%8A%E3%83%86%E3%82%A3%E3%83%BC%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[メリー](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モロゾフ](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%AD%E3%82%BE%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モンシェール](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%B3%E3%82%B7%E3%82%A7%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[モンロワール](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%B3%E3%83%AD%E3%83%AF%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ユーハイム](https://www.google.com/maps/search/?api=1&query=%E3%83%A6%E3%83%BC%E3%83%8F%E3%82%A4%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヨックモック](https://www.google.com/maps/search/?api=1&query=%E3%83%A8%E3%83%83%E3%82%AF%E3%83%A2%E3%83%83%E3%82%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ラ・メゾン・デュ・ショコラ](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BB%E3%83%A1%E3%82%BE%E3%83%B3%E3%83%BB%E3%83%87%E3%83%A5%E3%83%BB%E3%82%B7%E3%83%A7%E3%82%B3%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ロダス](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%80%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[一心堂](https://www.google.com/maps/search/?api=1&query=%E4%B8%80%E5%BF%83%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三田屋](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E7%94%B0%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[両口屋是清](https://www.google.com/maps/search/?api=1&query=%E4%B8%A1%E5%8F%A3%E5%B1%8B%E6%98%AF%E6%B8%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中村藤吉本店](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E6%9D%91%E8%97%A4%E5%90%89%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中田屋](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E7%94%B0%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[五十鈴茶屋](https://www.google.com/maps/search/?api=1&query=%E4%BA%94%E5%8D%81%E9%88%B4%E8%8C%B6%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[五感](https://www.google.com/maps/search/?api=1&query=%E4%BA%94%E6%84%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[京煎堂](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E7%85%8E%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[仙太郎](https://www.google.com/maps/search/?api=1&query=%E4%BB%99%E5%A4%AA%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[共楽堂](https://www.google.com/maps/search/?api=1&query=%E5%85%B1%E6%A5%BD%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[利久ぷらすキッチン](https://www.google.com/maps/search/?api=1&query=%E5%88%A9%E4%B9%85%E3%81%B7%E3%82%89%E3%81%99%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北野坂](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E9%87%8E%E5%9D%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[双樹](https://www.google.com/maps/search/?api=1&query=%E5%8F%8C%E6%A8%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[古市庵](https://www.google.com/maps/search/?api=1&query=%E5%8F%A4%E5%B8%82%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[叶匠壽庵](https://www.google.com/maps/search/?api=1&query=%E5%8F%B6%E5%8C%A0%E5%A3%BD%E5%BA%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[和さいの国](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E3%81%95%E3%81%84%E3%81%AE%E5%9B%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[四季の折詰 徳（のり）](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E5%AD%A3%E3%81%AE%E6%8A%98%E8%A9%B0%20%E5%BE%B3%EF%BC%88%E3%81%AE%E3%82%8A%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[四陸](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E9%99%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[地雷也](https://www.google.com/maps/search/?api=1&query=%E5%9C%B0%E9%9B%B7%E4%B9%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大寅](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%AF%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪王](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E7%8E%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪阪急内郵便局](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%98%AA%E6%80%A5%E5%86%85%E9%83%B5%E4%BE%BF%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[妻家房](https://www.google.com/maps/search/?api=1&query=%E5%A6%BB%E5%AE%B6%E6%88%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[小布施堂](https://www.google.com/maps/search/?api=1&query=%E5%B0%8F%E5%B8%83%E6%96%BD%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[嶋屋](https://www.google.com/maps/search/?api=1&query=%E5%B6%8B%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[心亭](https://www.google.com/maps/search/?api=1&query=%E5%BF%83%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新宿高野](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E5%AE%BF%E9%AB%98%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[本高砂屋](https://www.google.com/maps/search/?api=1&query=%E6%9C%AC%E9%AB%98%E7%A0%82%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[柿の葉すし本舗たなか](https://www.google.com/maps/search/?api=1&query=%E6%9F%BF%E3%81%AE%E8%91%89%E3%81%99%E3%81%97%E6%9C%AC%E8%88%97%E3%81%9F%E3%81%AA%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[柿千](https://www.google.com/maps/search/?api=1&query=%E6%9F%BF%E5%8D%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[桂新堂](https://www.google.com/maps/search/?api=1&query=%E6%A1%82%E6%96%B0%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅の花](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E3%81%AE%E8%8A%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[満月](https://www.google.com/maps/search/?api=1&query=%E6%BA%80%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[牛めし つの田](https://www.google.com/maps/search/?api=1&query=%E7%89%9B%E3%82%81%E3%81%97%20%E3%81%A4%E3%81%AE%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[珍々堂](https://www.google.com/maps/search/?api=1&query=%E7%8F%8D%E3%80%85%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[琥珀糖Okada](https://www.google.com/maps/search/?api=1&query=%E7%90%A5%E7%8F%80%E7%B3%96Okada%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[百椀](https://www.google.com/maps/search/?api=1&query=%E7%99%BE%E6%A4%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[神戸風月堂](https://www.google.com/maps/search/?api=1&query=%E7%A5%9E%E6%88%B8%E9%A2%A8%E6%9C%88%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[緑寿庵清水](https://www.google.com/maps/search/?api=1&query=%E7%B7%91%E5%AF%BF%E5%BA%B5%E6%B8%85%E6%B0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[美濃吉](https://www.google.com/maps/search/?api=1&query=%E7%BE%8E%E6%BF%83%E5%90%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[萩月](https://www.google.com/maps/search/?api=1&query=%E8%90%A9%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[融合](https://www.google.com/maps/search/?api=1&query=%E8%9E%8D%E5%90%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豆狸](https://www.google.com/maps/search/?api=1&query=%E8%B1%86%E7%8B%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[赤福](https://www.google.com/maps/search/?api=1&query=%E8%B5%A4%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[足立音衛門](https://www.google.com/maps/search/?api=1&query=%E8%B6%B3%E7%AB%8B%E9%9F%B3%E8%A1%9B%E9%96%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[辻利兵衛本店](https://www.google.com/maps/search/?api=1&query=%E8%BE%BB%E5%88%A9%E5%85%B5%E8%A1%9B%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[銀座アスター](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%BA%A7%E3%82%A2%E3%82%B9%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[銀座ハゲ天](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%BA%A7%E3%83%8F%E3%82%B2%E5%A4%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[銀閣寺大西](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E9%96%A3%E5%AF%BA%E5%A4%A7%E8%A5%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鎌倉紅谷](https://www.google.com/maps/search/?api=1&query=%E9%8E%8C%E5%80%89%E7%B4%85%E8%B0%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[風雅](https://www.google.com/maps/search/?api=1&query=%E9%A2%A8%E9%9B%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚やの鮨 北辰](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%E3%82%84%E3%81%AE%E9%AE%A8%20%E5%8C%97%E8%BE%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚伊](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%E4%BC%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚道楽](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%E9%81%93%E6%A5%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鰻萬](https://www.google.com/maps/search/?api=1&query=%E9%B0%BB%E8%90%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴屋八幡](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E5%B1%8B%E5%85%AB%E5%B9%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴屋吉信](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E5%B1%8B%E5%90%89%E4%BF%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[黒船](https://www.google.com/maps/search/?api=1&query=%E9%BB%92%E8%88%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鼓月](https://www.google.com/maps/search/?api=1&query=%E9%BC%93%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[福砂屋](https://www.google.com/maps/search/?api=1&query=%EF%A8%9B%E7%A0%82%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[＆ OKOSHI（アンド オコシ）](https://www.google.com/maps/search/?api=1&query=%EF%BC%86%20OKOSHI%EF%BC%88%E3%82%A2%E3%83%B3%E3%83%89%20%E3%82%AA%E3%82%B3%E3%82%B7%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（0 間）通道：上層通道（1F/2F）；連接器：這層沒有區塊
  （沒有店）
- **2F**（1 間）通道：上層通道（1F/2F）；連接器：這層沒有區塊
  [コスメキッチンリュクス](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B9%E3%83%A1%E3%82%AD%E3%83%83%E3%83%81%E3%83%B3%E3%83%AA%E3%83%A5%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **12F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [グリルキャピタル東洋亭](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%E3%82%AD%E3%83%A3%E3%83%94%E3%82%BF%E3%83%AB%E6%9D%B1%E6%B4%8B%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **13F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [シャンデリアテーブル](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%83%A3%E3%83%B3%E3%83%87%E3%83%AA%E3%82%A2%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ハービスENT](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%93%E3%82%B9ENT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Antico Caffe Al Avis](https://www.google.com/maps/search/?api=1&query=Antico%20Caffe%20Al%20Avis%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：只有卡片；連接器：這層沒有區塊
  [Gucci](https://www.google.com/maps/search/?api=1&query=Gucci%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TIFFANY&CO.](https://www.google.com/maps/search/?api=1&query=TIFFANY%26CO.%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[cafe boo](https://www.google.com/maps/search/?api=1&query=cafe%20boo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[リストランテ ル・ミディ ひらまつ](https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%82%B9%E3%83%88%E3%83%A9%E3%83%B3%E3%83%86%20%E3%83%AB%E3%83%BB%E3%83%9F%E3%83%87%E3%82%A3%20%E3%81%B2%E3%82%89%E3%81%BE%E3%81%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [grand musée](https://www.google.com/maps/search/?api=1&query=grand%20mus%C3%A9e%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ソニーストア](https://www.google.com/maps/search/?api=1&query=%E3%82%BD%E3%83%8B%E3%83%BC%E3%82%B9%E3%83%88%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ACTⅢ](https://www.google.com/maps/search/?api=1&query=ACT%E2%85%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [Jazz On Top](https://www.google.com/maps/search/?api=1&query=Jazz%20On%20Top%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ディスクユニオン](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A3%E3%82%B9%E3%82%AF%E3%83%A6%E3%83%8B%E3%82%AA%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[創菜酒房おん](https://www.google.com/maps/search/?api=1&query=%E5%89%B5%E8%8F%9C%E9%85%92%E6%88%BF%E3%81%8A%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [メロンブックス](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%83%AD%E3%83%B3%E3%83%96%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[京風 青山](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E9%A2%A8%20%E9%9D%92%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[豆吉](https://www.google.com/maps/search/?api=1&query=%E8%B1%86%E5%90%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島アーバンライフ](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%82%A2%E3%83%BC%E3%83%90%E3%83%B3%E3%83%A9%E3%82%A4%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ラ・クレール](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%BB%E3%82%AF%E3%83%AC%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[堂島かつの](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%81%8B%E3%81%A4%E3%81%AE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：只有卡片；連接器：這層沒有區塊
  [Osteria da Paolo](https://www.google.com/maps/search/?api=1&query=Osteria%20da%20Paolo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セルフうどん ひろひろ](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%AB%E3%83%95%E3%81%86%E3%81%A9%E3%82%93%20%E3%81%B2%E3%82%8D%E3%81%B2%E3%82%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミーユ](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%BC%E3%83%A6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[地鶏旬菜 心水](https://www.google.com/maps/search/?api=1&query=%E5%9C%B0%E9%B6%8F%E6%97%AC%E8%8F%9C%20%E5%BF%83%E6%B0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ギャザ阪急](https://www.google.com/maps/search/?api=1&query=%E3%82%AE%E3%83%A3%E3%82%B6%E9%98%AA%E6%80%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [一蘭](https://www.google.com/maps/search/?api=1&query=%E4%B8%80%E8%98%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ESPRIT](https://www.google.com/maps/search/?api=1&query=ESPRIT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Griante](https://www.google.com/maps/search/?api=1&query=Griante%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [土佐清水ワールド](https://www.google.com/maps/search/?api=1&query=%E5%9C%9F%E4%BD%90%E6%B8%85%E6%B0%B4%E3%83%AF%E3%83%BC%E3%83%AB%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [梅田ごだいご](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%81%94%E3%81%A0%E3%81%84%E3%81%94%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [塚田農場](https://www.google.com/maps/search/?api=1&query=%E5%A1%9A%E7%94%B0%E8%BE%B2%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [NU茶屋町](https://www.google.com/maps/search/?api=1&query=NU%E8%8C%B6%E5%B1%8B%E7%94%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Drunk Bears](https://www.google.com/maps/search/?api=1&query=Drunk%20Bears%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [旅籠](https://www.google.com/maps/search/?api=1&query=%E6%97%85%E7%B1%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [WIRED CAFE](https://www.google.com/maps/search/?api=1&query=WIRED%20CAFE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [イシバシ楽器](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%82%B7%E3%83%90%E3%82%B7%E6%A5%BD%E5%99%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タワーレコード](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AF%E3%83%BC%E3%83%AC%E3%82%B3%E3%83%BC%E3%83%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪富国生命ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E5%AF%8C%E5%9B%BD%E7%94%9F%E5%91%BD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器 `g07` 通道（推測）、`w17` 電扶梯（未核對）、`w18` 電梯（推測）
  [サブウェイ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%82%A6%E3%82%A7%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（4 間）通道：只有卡片；連接器 `w17` 電扶梯（未核對）、`w18` 電梯（推測）、`w19` 通道（未核對）
  [Buzz](https://www.google.com/maps/search/?api=1&query=Buzz%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[うどん しのぶ庵 梅田店](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%A9%E3%82%93%20%E3%81%97%E3%81%AE%E3%81%B6%E5%BA%B5%20%E6%A2%85%E7%94%B0%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゆかり](https://www.google.com/maps/search/?api=1&query=%E3%82%86%E3%81%8B%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[リンガーハット](https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%83%B3%E3%82%AC%E3%83%BC%E3%83%8F%E3%83%83%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [EXCEL UMEDA](https://www.google.com/maps/search/?api=1&query=EXCEL%20UMEDA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [焼肉左近](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%E5%B7%A6%E8%BF%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [はなれ](https://www.google.com/maps/search/?api=1&query=%E3%81%AF%E3%81%AA%E3%82%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[四季彩](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E5%AD%A3%E5%BD%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鶏っく](https://www.google.com/maps/search/?api=1&query=%E9%B6%8F%E3%81%A3%E3%81%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [藁蔵](https://www.google.com/maps/search/?api=1&query=%E8%97%81%E8%94%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [阪急グランドビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [りそな銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%8A%E3%81%9D%E3%81%AA%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三井住友銀行](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E4%BD%8F%E5%8F%8B%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三菱UFJ銀行](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E8%8F%B1UFJ%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [三井住友信託銀行](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E4%BD%8F%E5%8F%8B%E4%BF%A1%E8%A8%97%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新生銀行](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E7%94%9F%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [GUILDビル](https://www.google.com/maps/search/?api=1&query=GUILD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [カラダメンテ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%A9%E3%83%80%E3%83%A1%E3%83%B3%E3%83%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [美容室ベルタ](https://www.google.com/maps/search/?api=1&query=%E7%BE%8E%E5%AE%B9%E5%AE%A4%E3%83%99%E3%83%AB%E3%82%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [アイラッシュサロン デイジー バイ アルテフィーチェ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%A4%E3%83%A9%E3%83%83%E3%82%B7%E3%83%A5%E3%82%B5%E3%83%AD%E3%83%B3%20%E3%83%87%E3%82%A4%E3%82%B8%E3%83%BC%20%E3%83%90%E3%82%A4%20%E3%82%A2%E3%83%AB%E3%83%86%E3%83%95%E3%82%A3%E3%83%BC%E3%83%81%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [髪質改善 エレナ バイ アルテフィーチェ](https://www.google.com/maps/search/?api=1&query=%E9%AB%AA%E8%B3%AA%E6%94%B9%E5%96%84%20%E3%82%A8%E3%83%AC%E3%83%8A%20%E3%83%90%E3%82%A4%20%E3%82%A2%E3%83%AB%E3%83%86%E3%83%95%E3%82%A3%E3%83%BC%E3%83%81%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **10F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Total Beauty Salon SINCE+](https://www.google.com/maps/search/?api=1&query=Total%20Beauty%20Salon%20SINCE%2B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [阪急芝田町ビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E8%8A%9D%E7%94%B0%E7%94%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **5F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ナチュラーレ](https://www.google.com/maps/search/?api=1&query=%E3%83%8A%E3%83%81%E3%83%A5%E3%83%A9%E3%83%BC%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファストネイル](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%82%B9%E3%83%88%E3%83%8D%E3%82%A4%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Bodysh](https://www.google.com/maps/search/?api=1&query=Bodysh%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **10F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [RentalHakama&Kimono ange](https://www.google.com/maps/search/?api=1&query=RentalHakama%26Kimono%20ange%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [幸田 ビル](https://www.google.com/maps/search/?api=1&query=%E5%B9%B8%E7%94%B0%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [Kitchen Lemon Bar](https://www.google.com/maps/search/?api=1&query=Kitchen%20Lemon%20Bar%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [デイリーヤマザキ](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A4%E3%83%AA%E3%83%BC%E3%83%A4%E3%83%9E%E3%82%B6%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [焼肉心たけ](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%E5%BF%83%E3%81%9F%E3%81%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [OSビル](https://www.google.com/maps/search/?api=1&query=OS%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [くら寿司](https://www.google.com/maps/search/?api=1&query=%E3%81%8F%E3%82%89%E5%AF%BF%E5%8F%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ワイモバイル](https://www.google.com/maps/search/?api=1&query=%E3%83%AF%E3%82%A4%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [かるがも薬局](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%82%8B%E3%81%8C%E3%82%82%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [北大阪角田町ビル](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E5%A4%A7%E9%98%AA%E8%A7%92%E7%94%B0%E7%94%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [丸亀製麺](https://www.google.com/maps/search/?api=1&query=%E4%B8%B8%E4%BA%80%E8%A3%BD%E9%BA%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[肉汁餃子のダンダダン](https://www.google.com/maps/search/?api=1&query=%E8%82%89%E6%B1%81%E9%A4%83%E5%AD%90%E3%81%AE%E3%83%80%E3%83%B3%E3%83%80%E3%83%80%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [しゃぶしゃぶ温野菜](https://www.google.com/maps/search/?api=1&query=%E3%81%97%E3%82%83%E3%81%B6%E3%81%97%E3%82%83%E3%81%B6%E6%B8%A9%E9%87%8E%E8%8F%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [3.6.5酒場](https://www.google.com/maps/search/?api=1&query=3.6.5%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [EST](https://www.google.com/maps/search/?api=1&query=EST%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [R&E](https://www.google.com/maps/search/?api=1&query=R%26E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[The Alley](https://www.google.com/maps/search/?api=1&query=The%20Alley%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [eイヤホン](https://www.google.com/maps/search/?api=1&query=e%E3%82%A4%E3%83%A4%E3%83%9B%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋千代田ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E5%8D%83%E4%BB%A3%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（4 間）通道：只有卡片；連接器：這層沒有區塊
  [Charlotte](https://www.google.com/maps/search/?api=1&query=Charlotte%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[bar Arpeggio](https://www.google.com/maps/search/?api=1&query=bar%20Arpeggio%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[和しん](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E3%81%97%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麻辣担々麺 堂島](https://www.google.com/maps/search/?api=1&query=%E9%BA%BB%E8%BE%A3%E6%8B%85%E3%80%85%E9%BA%BA%20%E5%A0%82%E5%B3%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [阪急かっぱ横丁](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%81%8B%E3%81%A3%E3%81%B1%E6%A8%AA%E4%B8%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [うめ八](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%82%81%E5%85%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ザ シティ ベーカリー](https://www.google.com/maps/search/?api=1&query=%E3%82%B6%20%E3%82%B7%E3%83%86%E3%82%A3%20%E3%83%99%E3%83%BC%E3%82%AB%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶏の諺](https://www.google.com/maps/search/?api=1&query=%E9%B6%8F%E3%81%AE%E8%AB%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サンマルクカフェ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%9E%E3%83%AB%E3%82%AF%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島アバンザ](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%82%A2%E3%83%90%E3%83%B3%E3%82%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [Holly's Café](https://www.google.com/maps/search/?api=1&query=Holly%27s%20Caf%C3%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[OUTBACK STEAKHOUSE](https://www.google.com/maps/search/?api=1&query=OUTBACK%20STEAKHOUSE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ギフショナリー・デルタ](https://www.google.com/maps/search/?api=1&query=%E3%82%AE%E3%83%95%E3%82%B7%E3%83%A7%E3%83%8A%E3%83%AA%E3%83%BC%E3%83%BB%E3%83%87%E3%83%AB%E3%82%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [関電不動産西梅田ビル](https://www.google.com/maps/search/?api=1&query=%E9%96%A2%E9%9B%BB%E4%B8%8D%E5%8B%95%E7%94%A3%E8%A5%BF%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [敦煌](https://www.google.com/maps/search/?api=1&query=%E6%95%A6%E7%85%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [SSS Kaneko Stretch](https://www.google.com/maps/search/?api=1&query=SSS%20Kaneko%20Stretch%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[nail salon Sou](https://www.google.com/maps/search/?api=1&query=nail%20salon%20Sou%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[めし処はま栄](https://www.google.com/maps/search/?api=1&query=%E3%82%81%E3%81%97%E5%87%A6%E3%81%AF%E3%81%BE%E6%A0%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [北館](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（4 間）通道：只有卡片；連接器：這層沒有區塊
  [Craft Beer Base leaf](https://www.google.com/maps/search/?api=1&query=Craft%20Beer%20Base%20leaf%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[KOKO HEAD CAFE](https://www.google.com/maps/search/?api=1&query=KOKO%20HEAD%20CAFE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[有隣堂](https://www.google.com/maps/search/?api=1&query=%E6%9C%89%E9%9A%A3%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [富士ビル](https://www.google.com/maps/search/?api=1&query=%E5%AF%8C%E5%A3%AB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大黒屋](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%BB%92%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2

### [永楽ビル](https://www.google.com/maps/search/?api=1&query=%E6%B0%B8%E6%A5%BD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[最上](https://www.google.com/maps/search/?api=1&query=%E6%9C%80%E4%B8%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [割烹むつごろう](https://www.google.com/maps/search/?api=1&query=%E5%89%B2%E7%83%B9%E3%82%80%E3%81%A4%E3%81%94%E3%82%8D%E3%81%86%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [北シャトービル](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E3%82%B7%E3%83%A3%E3%83%88%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [MAGIC SOLEIL 太陽と魔法のレストラン](https://www.google.com/maps/search/?api=1&query=MAGIC%20SOLEIL%20%E5%A4%AA%E9%99%BD%E3%81%A8%E9%AD%94%E6%B3%95%E3%81%AE%E3%83%AC%E3%82%B9%E3%83%88%E3%83%A9%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ALCHERINGA](https://www.google.com/maps/search/?api=1&query=ALCHERINGA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [メイプルビル芝田](https://www.google.com/maps/search/?api=1&query=%E3%83%A1%E3%82%A4%E3%83%97%E3%83%AB%E3%83%93%E3%83%AB%E8%8A%9D%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [炭火焼権兵衛](https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%81%AB%E7%84%BC%E6%A8%A9%E5%85%B5%E8%A1%9B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [球児先生](https://www.google.com/maps/search/?api=1&query=%E7%90%83%E5%85%90%E5%85%88%E7%94%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [水野ビル（茶屋町）](https://www.google.com/maps/search/?api=1&query=%E6%B0%B4%E9%87%8E%E3%83%93%E3%83%AB%EF%BC%88%E8%8C%B6%E5%B1%8B%E7%94%BA%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [PALM Cafe & Creperie](https://www.google.com/maps/search/?api=1&query=PALM%20Cafe%20%26%20Creperie%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Reny bagel](https://www.google.com/maps/search/?api=1&query=Reny%20bagel%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[天丼ASAHI](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E4%B8%BCASAHI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [高橋ビルディング](https://www.google.com/maps/search/?api=1&query=%E9%AB%98%E6%A9%8B%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [吉野家](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E9%87%8E%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [パールホワイトニング](https://www.google.com/maps/search/?api=1&query=%E3%83%91%E3%83%BC%E3%83%AB%E3%83%9B%E3%83%AF%E3%82%A4%E3%83%88%E3%83%8B%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **7F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スマホ修理王](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%9E%E3%83%9B%E4%BF%AE%E7%90%86%E7%8E%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [SWING うめだ](https://www.google.com/maps/search/?api=1&query=SWING%20%E3%81%86%E3%82%81%E3%81%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [にしむら珈琲店](https://www.google.com/maps/search/?api=1&query=%E3%81%AB%E3%81%97%E3%82%80%E3%82%89%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スシロー](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%B7%E3%83%AD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [かに道楽](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%AB%E9%81%93%E6%A5%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [扇会館](https://www.google.com/maps/search/?api=1&query=%E6%89%87%E4%BC%9A%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [いっとく](https://www.google.com/maps/search/?api=1&query=%E3%81%84%E3%81%A3%E3%81%A8%E3%81%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[まんねん](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%82%93%E3%81%AD%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [明治安田生命 大阪梅田ビル](https://www.google.com/maps/search/?api=1&query=%E6%98%8E%E6%B2%BB%E5%AE%89%E7%94%B0%E7%94%9F%E5%91%BD%20%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [クオール薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%82%AA%E3%83%BC%E3%83%AB%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サイゼリヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%A4%E3%82%BC%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[饂飩四国](https://www.google.com/maps/search/?api=1&query=%E9%A5%82%E9%A3%A9%E5%9B%9B%E5%9B%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [クニタビル](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%8B%E3%82%BF%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [お好み焼三代目てんぐ](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E5%A5%BD%E3%81%BF%E7%84%BC%E4%B8%89%E4%BB%A3%E7%9B%AE%E3%81%A6%E3%82%93%E3%81%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [沖縄居酒屋ハイサイ](https://www.google.com/maps/search/?api=1&query=%E6%B2%96%E7%B8%84%E5%B1%85%E9%85%92%E5%B1%8B%E3%83%8F%E3%82%A4%E3%82%B5%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [KHAIR](https://www.google.com/maps/search/?api=1&query=KHAIR%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島 メリー センター](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%20%E3%83%A1%E3%83%AA%E3%83%BC%20%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [凡](https://www.google.com/maps/search/?api=1&query=%E5%87%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [こぶた](https://www.google.com/maps/search/?api=1&query=%E3%81%93%E3%81%B6%E3%81%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ぼん次](https://www.google.com/maps/search/?api=1&query=%E3%81%BC%E3%82%93%E6%AC%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [吉紹ビル](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E7%B4%B9%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [もぐら](https://www.google.com/maps/search/?api=1&query=%E3%82%82%E3%81%90%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [雪月花](https://www.google.com/maps/search/?api=1&query=%E9%9B%AA%E6%9C%88%E8%8A%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [個室和食 ほたる](https://www.google.com/maps/search/?api=1&query=%E5%80%8B%E5%AE%A4%E5%92%8C%E9%A3%9F%20%E3%81%BB%E3%81%9F%E3%82%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅仙堂ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E4%BB%99%E5%A0%82%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [乃が美](https://www.google.com/maps/search/?api=1&query=%E4%B9%83%E3%81%8C%E7%BE%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅仙堂](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E4%BB%99%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅田1923](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B01923%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ハービスOSAKA](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%93%E3%82%B9OSAKA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [そじ坊](https://www.google.com/maps/search/?api=1&query=%E3%81%9D%E3%81%98%E5%9D%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[丸福珈琲店](https://www.google.com/maps/search/?api=1&query=%E4%B8%B8%E7%A6%8F%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[牛たん焼き仙台辺見](https://www.google.com/maps/search/?api=1&query=%E7%89%9B%E3%81%9F%E3%82%93%E7%84%BC%E3%81%8D%E4%BB%99%E5%8F%B0%E8%BE%BA%E8%A6%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [北阪急ビル](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E9%98%AA%E6%80%A5%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [TeTe](https://www.google.com/maps/search/?api=1&query=TeTe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドコモショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%82%B3%E3%83%A2%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [コンタクトのアイシティ](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%B3%E3%82%BF%E3%82%AF%E3%83%88%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B7%E3%83%86%E3%82%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [阪神産經桜橋ビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E7%94%A3%E7%B6%93%E6%A1%9C%E6%A9%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [brasserie boo](https://www.google.com/maps/search/?api=1&query=brasserie%20boo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[パシオンエナチュール](https://www.google.com/maps/search/?api=1&query=%E3%83%91%E3%82%B7%E3%82%AA%E3%83%B3%E3%82%A8%E3%83%8A%E3%83%81%E3%83%A5%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[北大阪産経新聞販売株式会社](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E5%A4%A7%E9%98%AA%E7%94%A3%E7%B5%8C%E6%96%B0%E8%81%9E%E8%B2%A9%E5%A3%B2%E6%A0%AA%E5%BC%8F%E4%BC%9A%E7%A4%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [曽根崎センタービル](https://www.google.com/maps/search/?api=1&query=%E6%9B%BD%E6%A0%B9%E5%B4%8E%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [焼肉 河童](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%20%E6%B2%B3%E7%AB%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [杉玉](https://www.google.com/maps/search/?api=1&query=%E6%9D%89%E7%8E%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [OIT梅田タワー](https://www.google.com/maps/search/?api=1&query=OIT%E6%A2%85%E7%94%B0%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [WHARF](https://www.google.com/maps/search/?api=1&query=WHARF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Eggs ‘n Things](https://www.google.com/maps/search/?api=1&query=Eggs%20%E2%80%98n%20Things%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **21F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [リストランテ 翔21](https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%82%B9%E3%83%88%E3%83%A9%E3%83%B3%E3%83%86%20%E7%BF%9421%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ガーデン6](https://www.google.com/maps/search/?api=1&query=%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B36%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [CAFFE PIAZZA DEL POPOLO](https://www.google.com/maps/search/?api=1&query=CAFFE%20PIAZZA%20DEL%20POPOLO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CoCo壱番屋](https://www.google.com/maps/search/?api=1&query=CoCo%E5%A3%B1%E7%95%AA%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドトールコーヒーショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%88%E3%83%BC%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [加納ビル](https://www.google.com/maps/search/?api=1&query=%E5%8A%A0%E7%B4%8D%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [らーめん 亀王](https://www.google.com/maps/search/?api=1&query=%E3%82%89%E3%83%BC%E3%82%81%E3%82%93%20%E4%BA%80%E7%8E%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [つる家](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%82%8B%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [うまみ屋](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%BE%E3%81%BF%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [K'sスクエアビル](https://www.google.com/maps/search/?api=1&query=K%27s%E3%82%B9%E3%82%AF%E3%82%A8%E3%82%A2%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [あまつ](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%BE%E3%81%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大松](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E6%9D%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[天神ホール](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E7%A5%9E%E3%83%9B%E3%83%BC%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [小蝶ビル](https://www.google.com/maps/search/?api=1&query=%E5%B0%8F%E8%9D%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Bar Craftman](https://www.google.com/maps/search/?api=1&query=Bar%20Craftman%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Bar グリッター](https://www.google.com/maps/search/?api=1&query=Bar%20%E3%82%B0%E3%83%AA%E3%83%83%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ステーキ屋根裏](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%86%E3%83%BC%E3%82%AD%E5%B1%8B%E6%A0%B9%E8%A3%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [イースクエア茶屋町](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%BC%E3%82%B9%E3%82%AF%E3%82%A8%E3%82%A2%E8%8C%B6%E5%B1%8B%E7%94%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **4F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [KI.CHI.RI](https://www.google.com/maps/search/?api=1&query=KI.CHI.RI%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[真菜也](https://www.google.com/maps/search/?api=1&query=%E7%9C%9F%E8%8F%9C%E4%B9%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スシロー](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%B7%E3%83%AD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅新 ポン ・ ヌーボー ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E6%96%B0%20%E3%83%9D%E3%83%B3%20%E3%83%BB%20%E3%83%8C%E3%83%BC%E3%83%9C%E3%83%BC%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [NORTH BAR](https://www.google.com/maps/search/?api=1&query=NORTH%20BAR%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [常夜燈](https://www.google.com/maps/search/?api=1&query=%E5%B8%B8%E5%A4%9C%E7%87%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [グリル ロア](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%20%E3%83%AD%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ジャスミン曽根崎ビル](https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%A3%E3%82%B9%E3%83%9F%E3%83%B3%E6%9B%BD%E6%A0%B9%E5%B4%8E%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **4F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [焼鳥 裕 一番弟子](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E9%B3%A5%20%E8%A3%95%20%E4%B8%80%E7%95%AA%E5%BC%9F%E5%AD%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[雲隠れ](https://www.google.com/maps/search/?api=1&query=%E9%9B%B2%E9%9A%A0%E3%82%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [焼肉忍鬨](https://www.google.com/maps/search/?api=1&query=%E7%84%BC%E8%82%89%E5%BF%8D%E9%AC%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [松本ビル](https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E6%9C%AC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [GINZA BLV](https://www.google.com/maps/search/?api=1&query=GINZA%20BLV%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **8F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [HEAD SPA 空 Kuu](https://www.google.com/maps/search/?api=1&query=HEAD%20SPA%20%E7%A9%BA%20Kuu%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **9F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [BODY SPA SORA](https://www.google.com/maps/search/?api=1&query=BODY%20SPA%20SORA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第2柴田ビル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC2%E6%9F%B4%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（3 間）通道：只有卡片；連接器：這層沒有區塊
  [Calm](https://www.google.com/maps/search/?api=1&query=Calm%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かがやきダイナー](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%8C%E3%82%84%E3%81%8D%E3%83%80%E3%82%A4%E3%83%8A%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[麺酒場 零](https://www.google.com/maps/search/?api=1&query=%E9%BA%BA%E9%85%92%E5%A0%B4%20%E9%9B%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田スカイビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%B9%E3%82%AB%E3%82%A4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [新梅田シティ内郵便局](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E6%A2%85%E7%94%B0%E3%82%B7%E3%83%86%E3%82%A3%E5%86%85%E9%83%B5%E4%BE%BF%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [オカシパワーバイバウンドハウス](https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%82%AB%E3%82%B7%E3%83%91%E3%83%AF%E3%83%BC%E3%83%90%E3%82%A4%E3%83%90%E3%82%A6%E3%83%B3%E3%83%89%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋御幸ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E5%BE%A1%E5%B9%B8%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [コメダ珈琲店](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%A1%E3%83%80%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田ダイビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%83%80%E3%82%A4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [Holly's Café](https://www.google.com/maps/search/?api=1&query=Holly%27s%20Caf%C3%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日本生命梅田ビル](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E6%9C%AC%E7%94%9F%E5%91%BD%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [デイリーヤマザキ](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A4%E3%83%AA%E3%83%BC%E3%83%A4%E3%83%9E%E3%82%B6%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドトールコーヒーショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%88%E3%83%BC%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [近鉄堂島ビル](https://www.google.com/maps/search/?api=1&query=%E8%BF%91%E9%89%84%E5%A0%82%E5%B3%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [HONMA](https://www.google.com/maps/search/?api=1&query=HONMA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [浪速ビル](https://www.google.com/maps/search/?api=1&query=%E6%B5%AA%E9%80%9F%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [hannoc](https://www.google.com/maps/search/?api=1&query=hannoc%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [お初天神ビル](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E5%88%9D%E5%A4%A9%E7%A5%9E%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [デイリーヤマザキ](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A4%E3%83%AA%E3%83%BC%E3%83%A4%E3%83%9E%E3%82%B6%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ABC-MART梅田ビル](https://www.google.com/maps/search/?api=1&query=ABC-MART%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ダイソー](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%BD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サンマルクカフェ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%9E%E3%83%AB%E3%82%AF%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋第一ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E7%AC%AC%E4%B8%80%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [和牛の郷](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E7%89%9B%E3%81%AE%E9%83%B7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[得正](https://www.google.com/maps/search/?api=1&query=%E5%BE%97%E6%AD%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [MF桜橋ビル](https://www.google.com/maps/search/?api=1&query=MF%E6%A1%9C%E6%A9%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ローソン銀行](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [澤田東急ビル](https://www.google.com/maps/search/?api=1&query=%E6%BE%A4%E7%94%B0%E6%9D%B1%E6%80%A5%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [たか鳥](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%8B%E9%B3%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ガーデン5](https://www.google.com/maps/search/?api=1&query=%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B35%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [きじ](https://www.google.com/maps/search/?api=1&query=%E3%81%8D%E3%81%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[新和食 みやけ](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E5%92%8C%E9%A3%9F%20%E3%81%BF%E3%82%84%E3%81%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [クリエ 堂島](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%AA%E3%82%A8%20%E5%A0%82%E5%B3%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [un le pont](https://www.google.com/maps/search/?api=1&query=un%20le%20pont%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[アジアン王国](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%B8%E3%82%A2%E3%83%B3%E7%8E%8B%E5%9B%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [和光ビル](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E5%85%89%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [お酒処 ひら井](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E9%85%92%E5%87%A6%20%E3%81%B2%E3%82%89%E4%BA%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[グリル喫茶Ｋ](https://www.google.com/maps/search/?api=1&query=%E3%82%B0%E3%83%AA%E3%83%AB%E5%96%AB%E8%8C%B6%EF%BC%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [老松ビル](https://www.google.com/maps/search/?api=1&query=%E8%80%81%E6%9D%BE%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ホイマイギャラリー](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%82%A4%E3%83%9E%E3%82%A4%E3%82%AE%E3%83%A3%E3%83%A9%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [カナリヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%8A%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島プラザビル](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%83%97%E3%83%A9%E3%82%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [銀平はなれ](https://www.google.com/maps/search/?api=1&query=%E9%8A%80%E5%B9%B3%E3%81%AF%E3%81%AA%E3%82%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [やまや](https://www.google.com/maps/search/?api=1&query=%E3%82%84%E3%81%BE%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [マルイト西梅田ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%83%AB%E3%82%A4%E3%83%88%E8%A5%BF%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **8F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [エスカーレ](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%82%B9%E3%82%AB%E3%83%BC%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[隨緑亭](https://www.google.com/maps/search/?api=1&query=%E9%9A%A8%E7%B7%91%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島永和ビルディング](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E6%B0%B8%E5%92%8C%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [NITO](https://www.google.com/maps/search/?api=1&query=NITO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[関西画廊](https://www.google.com/maps/search/?api=1&query=%E9%96%A2%E8%A5%BF%E7%94%BB%E5%BB%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [酒井ビル](https://www.google.com/maps/search/?api=1&query=%E9%85%92%E4%BA%95%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [中華バル堂島](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E8%8F%AF%E3%83%90%E3%83%AB%E5%A0%82%E5%B3%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [徐針灸院](https://www.google.com/maps/search/?api=1&query=%E5%BE%90%E9%87%9D%E7%81%B8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [プラザ梅田ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%97%E3%83%A9%E3%82%B6%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[東梅田薬局](https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E6%A2%85%E7%94%B0%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第二渋観ビル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC%E4%BA%8C%E6%B8%8B%E8%A6%B3%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [和豊](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E8%B1%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [森元](https://www.google.com/maps/search/?api=1&query=%E6%A3%AE%E5%85%83%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第3シンコービル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC3%E3%82%B7%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Bisou](https://www.google.com/maps/search/?api=1&query=Bisou%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [渡邊咖喱](https://www.google.com/maps/search/?api=1&query=%E6%B8%A1%E9%82%8A%E5%92%96%E5%96%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田滋賀ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E6%BB%8B%E8%B3%80%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Holly's Cafe](https://www.google.com/maps/search/?api=1&query=Holly%27s%20Cafe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [滋賀銀行](https://www.google.com/maps/search/?api=1&query=%E6%BB%8B%E8%B3%80%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ミスターりんビル](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%82%B9%E3%82%BF%E3%83%BC%E3%82%8A%E3%82%93%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [HUB](https://www.google.com/maps/search/?api=1&query=HUB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [俺のフレンチ](https://www.google.com/maps/search/?api=1&query=%E4%BF%BA%E3%81%AE%E3%83%95%E3%83%AC%E3%83%B3%E3%83%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [USビル](https://www.google.com/maps/search/?api=1&query=US%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [秋吉](https://www.google.com/maps/search/?api=1&query=%E7%A7%8B%E5%90%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [天和](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E5%92%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島 地田ビル・Ⅲ](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%20%E5%9C%B0%E7%94%B0%E3%83%93%E3%83%AB%E3%83%BB%E2%85%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [仔牛](https://www.google.com/maps/search/?api=1&query=%E4%BB%94%E7%89%9B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [もっこすprimo](https://www.google.com/maps/search/?api=1&query=%E3%82%82%E3%81%A3%E3%81%93%E3%81%99primo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [花柳 ビル](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E6%9F%B3%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [Ohana](https://www.google.com/maps/search/?api=1&query=Ohana%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[華風　一軒目](https://www.google.com/maps/search/?api=1&query=%E8%8F%AF%E9%A2%A8%E3%80%80%E4%B8%80%E8%BB%92%E7%9B%AE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [アトレ御堂筋](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%88%E3%83%AC%E5%BE%A1%E5%A0%82%E7%AD%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ル・クロワッサン](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%83%BB%E3%82%AF%E3%83%AD%E3%83%AF%E3%83%83%E3%82%B5%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [新田バー](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E7%94%B0%E3%83%90%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [琴屋ビル](https://www.google.com/maps/search/?api=1&query=%E7%90%B4%E5%B1%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [彩り鍋 さかい](https://www.google.com/maps/search/?api=1&query=%E5%BD%A9%E3%82%8A%E9%8D%8B%20%E3%81%95%E3%81%8B%E3%81%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [NISHIDERIA 堀](https://www.google.com/maps/search/?api=1&query=NISHIDERIA%20%E5%A0%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [備後屋ビル](https://www.google.com/maps/search/?api=1&query=%E5%82%99%E5%BE%8C%E5%B1%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [漁火](https://www.google.com/maps/search/?api=1&query=%E6%BC%81%E7%81%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ダイコクドラッグ](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%B3%E3%82%AF%E3%83%89%E3%83%A9%E3%83%83%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ヒルトンプラザ ウエスト](https://www.google.com/maps/search/?api=1&query=%E3%83%92%E3%83%AB%E3%83%88%E3%83%B3%E3%83%97%E3%83%A9%E3%82%B6%20%E3%82%A6%E3%82%A8%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [Bvlgari](https://www.google.com/maps/search/?api=1&query=Bvlgari%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Louis Vuitton](https://www.google.com/maps/search/?api=1&query=Louis%20Vuitton%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [南館 パークタワー パークタワー](https://www.google.com/maps/search/?api=1&query=%E5%8D%97%E9%A4%A8%20%E3%83%91%E3%83%BC%E3%82%AF%E3%82%BF%E3%83%AF%E3%83%BC%20%E3%83%91%E3%83%BC%E3%82%AF%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Zara](https://www.google.com/maps/search/?api=1&query=Zara%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [うな富士](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%81%AA%E5%AF%8C%E5%A3%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [イノゲート大阪](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%8E%E3%82%B2%E3%83%BC%E3%83%88%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（0 間）通道：上層通道（1F/2F）；連接器：這層沒有區塊
  （沒有店）
- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [お好み焼き いまり](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E5%A5%BD%E3%81%BF%E7%84%BC%E3%81%8D%20%E3%81%84%E3%81%BE%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [夕霧そば瓢亭 バルチカ03店](https://www.google.com/maps/search/?api=1&query=%E5%A4%95%E9%9C%A7%E3%81%9D%E3%81%B0%E7%93%A2%E4%BA%AD%20%E3%83%90%E3%83%AB%E3%83%81%E3%82%AB03%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ヒルトンプラザ イースト](https://www.google.com/maps/search/?api=1&query=%E3%83%92%E3%83%AB%E3%83%88%E3%83%B3%E3%83%97%E3%83%A9%E3%82%B6%20%E3%82%A4%E3%83%BC%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [四季自然喰処 たちばな](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E5%AD%A3%E8%87%AA%E7%84%B6%E5%96%B0%E5%87%A6%20%E3%81%9F%E3%81%A1%E3%81%B0%E3%81%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（0 間）通道：地下通道網；連接器：這層沒有區塊
  （沒有店）
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [CENTRUM](https://www.google.com/maps/search/?api=1&query=CENTRUM%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋南ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E5%8D%97%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [attrait](https://www.google.com/maps/search/?api=1&query=attrait%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [YUCCA](https://www.google.com/maps/search/?api=1&query=YUCCA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [新堂島ビル](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E5%A0%82%E5%B3%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [和ダイニングゆめ咲小町](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E3%83%80%E3%82%A4%E3%83%8B%E3%83%B3%E3%82%B0%E3%82%86%E3%82%81%E5%92%B2%E5%B0%8F%E7%94%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [小林整骨院](https://www.google.com/maps/search/?api=1&query=%E5%B0%8F%E6%9E%97%E6%95%B4%E9%AA%A8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日食物産ビル](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E9%A3%9F%E7%89%A9%E7%94%A3%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [碧](https://www.google.com/maps/search/?api=1&query=%E7%A2%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [新時代](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E6%99%82%E4%BB%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [Nippo北新地ビル](https://www.google.com/maps/search/?api=1&query=Nippo%E5%8C%97%E6%96%B0%E5%9C%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [あぐー総本店小野](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%90%E3%83%BC%E7%B7%8F%E6%9C%AC%E5%BA%97%E5%B0%8F%E9%87%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[明石屋](https://www.google.com/maps/search/?api=1&query=%E6%98%8E%E7%9F%B3%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大橋 ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E6%A9%8B%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [ITOH](https://www.google.com/maps/search/?api=1&query=ITOH%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[くすりのライフライン](https://www.google.com/maps/search/?api=1&query=%E3%81%8F%E3%81%99%E3%82%8A%E3%81%AE%E3%83%A9%E3%82%A4%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [清和梅田ビル](https://www.google.com/maps/search/?api=1&query=%E6%B8%85%E5%92%8C%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（0 間）通道：地下通道網；連接器：這層沒有區塊
  （沒有店）
- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [国道 ビル](https://www.google.com/maps/search/?api=1&query=%E5%9B%BD%E9%81%93%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [whitebird](https://www.google.com/maps/search/?api=1&query=whitebird%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ビールと羊](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%83%BC%E3%83%AB%E3%81%A8%E7%BE%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島 センター ビル](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%20%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（2 間）通道：只有卡片；連接器：這層沒有區塊
  [GUT’S](https://www.google.com/maps/search/?api=1&query=GUT%E2%80%99S%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[田なか](https://www.google.com/maps/search/?api=1&query=%E7%94%B0%E3%81%AA%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋ホワイトビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E3%83%9B%E3%83%AF%E3%82%A4%E3%83%88%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [FIVEONE](https://www.google.com/maps/search/?api=1&query=FIVEONE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Menon](https://www.google.com/maps/search/?api=1&query=Menon%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [NAKAJIMA B.L.D](https://www.google.com/maps/search/?api=1&query=NAKAJIMA%20B.L.D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [THREE hair salon](https://www.google.com/maps/search/?api=1&query=THREE%20hair%20salon%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **6F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [luce e Magia.](https://www.google.com/maps/search/?api=1&query=luce%20e%20Magia.%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅新 スクエア](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E6%96%B0%20%E3%82%B9%E3%82%AF%E3%82%A8%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ニュー大東洋ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%A5%E3%83%BC%E5%A4%A7%E6%9D%B1%E6%B4%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [がんこ](https://www.google.com/maps/search/?api=1&query=%E3%81%8C%E3%82%93%E3%81%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日本生命梅田第二ビル](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E6%9C%AC%E7%94%9F%E5%91%BD%E6%A2%85%E7%94%B0%E7%AC%AC%E4%BA%8C%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [阪急 産業 梅田 ビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%20%E7%94%A3%E6%A5%AD%20%E6%A2%85%E7%94%B0%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [デイリーヤマザキ](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A4%E3%83%AA%E3%83%BC%E3%83%A4%E3%83%9E%E3%82%B6%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日生ビル 東館](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E7%94%9F%E3%83%93%E3%83%AB%20%E6%9D%B1%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅電ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E9%9B%BB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [松屋](https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [開成茶屋町ビルディング](https://www.google.com/maps/search/?api=1&query=%E9%96%8B%E6%88%90%E8%8C%B6%E5%B1%8B%E7%94%BA%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [かん菜](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%82%93%E8%8F%9C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田 清和 ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%20%E6%B8%85%E5%92%8C%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スギ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AE%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [若杉大阪駅前ビル](https://www.google.com/maps/search/?api=1&query=%E8%8B%A5%E6%9D%89%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋西ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E8%A5%BF%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [カツミ](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%84%E3%83%9F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大信東梅田ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E4%BF%A1%E6%9D%B1%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [六角鶏](https://www.google.com/maps/search/?api=1&query=%E5%85%AD%E8%A7%92%E9%B6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [伊勢屋ビル](https://www.google.com/maps/search/?api=1&query=%E4%BC%8A%E5%8B%A2%E5%B1%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [かどや](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%A9%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋深川ビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E6%B7%B1%E5%B7%9D%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [吉野家](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E9%87%8E%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大西茶屋町ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A5%BF%E8%8C%B6%E5%B1%8B%E7%94%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [daiei](https://www.google.com/maps/search/?api=1&query=daiei%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [田園ビル](https://www.google.com/maps/search/?api=1&query=%E7%94%B0%E5%9C%92%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [アレグレ](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%AC%E3%82%B0%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ビールディング北新地](https://www.google.com/maps/search/?api=1&query=%E3%83%93%E3%83%BC%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%E5%8C%97%E6%96%B0%E5%9C%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [北新地鍵屋ビル](https://www.google.com/maps/search/?api=1&query=%E5%8C%97%E6%96%B0%E5%9C%B0%E9%8D%B5%E5%B1%8B%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [エフワン](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%83%95%E3%83%AF%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [新日本新地ビル東館](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E6%97%A5%E6%9C%AC%E6%96%B0%E5%9C%B0%E3%83%93%E3%83%AB%E6%9D%B1%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Train Bar KODAMA](https://www.google.com/maps/search/?api=1&query=Train%20Bar%20KODAMA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大西ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A5%BF%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [松のや](https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E3%81%AE%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [SER TOWERS](https://www.google.com/maps/search/?api=1&query=SER%20TOWERS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [だまれトリ](https://www.google.com/maps/search/?api=1&query=%E3%81%A0%E3%81%BE%E3%82%8C%E3%83%88%E3%83%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋プラザビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8B%E3%83%97%E3%83%A9%E3%82%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第3青山ビル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC3%E9%9D%92%E5%B1%B1%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [カフェティン・デ・ブエノスアイレス](https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%95%E3%82%A7%E3%83%86%E3%82%A3%E3%83%B3%E3%83%BB%E3%83%87%E3%83%BB%E3%83%96%E3%82%A8%E3%83%8E%E3%82%B9%E3%82%A2%E3%82%A4%E3%83%AC%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [宇治電ビル](https://www.google.com/maps/search/?api=1&query=%E5%AE%87%E6%B2%BB%E9%9B%BB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ドトールコーヒーショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%88%E3%83%BC%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [寿 ビル](https://www.google.com/maps/search/?api=1&query=%E5%AF%BF%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [宇奈とと](https://www.google.com/maps/search/?api=1&query=%E5%AE%87%E5%A5%88%E3%81%A8%E3%81%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [楽ビル](https://www.google.com/maps/search/?api=1&query=%E6%A5%BD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [堂島グラッチェ](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%82%B0%E3%83%A9%E3%83%83%E3%83%81%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [Pearl Plaza](https://www.google.com/maps/search/?api=1&query=Pearl%20Plaza%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Yamatsuji](https://www.google.com/maps/search/?api=1&query=Yamatsuji%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [桜橋IMビル](https://www.google.com/maps/search/?api=1&query=%E6%A1%9C%E6%A9%8BIM%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [つるとんたん](https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%82%8B%E3%81%A8%E3%82%93%E3%81%9F%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [串かつだるま](https://www.google.com/maps/search/?api=1&query=%E4%B8%B2%E3%81%8B%E3%81%A4%E3%81%A0%E3%82%8B%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [だるま きわ味](https://www.google.com/maps/search/?api=1&query=%E3%81%A0%E3%82%8B%E3%81%BE%20%E3%81%8D%E3%82%8F%E5%91%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [サプライズビル](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%97%E3%83%A9%E3%82%A4%E3%82%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [花谷山中](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E8%B0%B7%E5%B1%B1%E4%B8%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [神産堂島ビル](https://www.google.com/maps/search/?api=1&query=%E7%A5%9E%E7%94%A3%E5%A0%82%E5%B3%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [囲炉裏と釜飯 しずる](https://www.google.com/maps/search/?api=1&query=%E5%9B%B2%E7%82%89%E8%A3%8F%E3%81%A8%E9%87%9C%E9%A3%AF%20%E3%81%97%E3%81%9A%E3%82%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [AD ビル 梅田](https://www.google.com/maps/search/?api=1&query=AD%20%E3%83%93%E3%83%AB%20%E6%A2%85%E7%94%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [安楽ビル](https://www.google.com/maps/search/?api=1&query=%E5%AE%89%E6%A5%BD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [堂島針灸接骨院](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E9%87%9D%E7%81%B8%E6%8E%A5%E9%AA%A8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [東洋ビル 新館](https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E6%B4%8B%E3%83%93%E3%83%AB%20%E6%96%B0%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [モンシェリー](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%83%B3%E3%82%B7%E3%82%A7%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第2大川ビル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC2%E5%A4%A7%E5%B7%9D%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [森乃お菓子](https://www.google.com/maps/search/?api=1&query=%E6%A3%AE%E4%B9%83%E3%81%8A%E8%8F%93%E5%AD%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [昭和ビル](https://www.google.com/maps/search/?api=1&query=%E6%98%AD%E5%92%8C%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [TeeTa](https://www.google.com/maps/search/?api=1&query=TeeTa%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [Access Building](https://www.google.com/maps/search/?api=1&query=Access%20Building%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [セブン-イレブン](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3-%E3%82%A4%E3%83%AC%E3%83%96%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [JPR 堂島 ビル](https://www.google.com/maps/search/?api=1&query=JPR%20%E5%A0%82%E5%B3%B6%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ロンドンティールーム](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%B3%E3%83%89%E3%83%B3%E3%83%86%E3%82%A3%E3%83%BC%E3%83%AB%E3%83%BC%E3%83%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ステージお初天神表参道ビル](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%83%86%E3%83%BC%E3%82%B8%E3%81%8A%E5%88%9D%E5%A4%A9%E7%A5%9E%E8%A1%A8%E5%8F%82%E9%81%93%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [しぇからしか](https://www.google.com/maps/search/?api=1&query=%E3%81%97%E3%81%87%E3%81%8B%E3%82%89%E3%81%97%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [NS bldg](https://www.google.com/maps/search/?api=1&query=NS%20bldg%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [花様](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E6%A7%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂北山二ビル](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%8C%97%E5%B1%B1%E4%BA%8C%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [くすの木](https://www.google.com/maps/search/?api=1&query=%E3%81%8F%E3%81%99%E3%81%AE%E6%9C%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ホテルモントレ ル・フレール大阪](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%83%86%E3%83%AB%E3%83%A2%E3%83%B3%E3%83%88%E3%83%AC%20%E3%83%AB%E3%83%BB%E3%83%95%E3%83%AC%E3%83%BC%E3%83%AB%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スギ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AE%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [エスパシオン梅田ビル](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%82%B9%E3%83%91%E3%82%B7%E3%82%AA%E3%83%B3%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [I-PRIMO](https://www.google.com/maps/search/?api=1&query=I-PRIMO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [東阪急ビル](https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E9%98%AA%E6%80%A5%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [九州うまか](https://www.google.com/maps/search/?api=1&query=%E4%B9%9D%E5%B7%9E%E3%81%86%E3%81%BE%E3%81%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [Sidetrip 11](https://www.google.com/maps/search/?api=1&query=Sidetrip%2011%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Three Field](https://www.google.com/maps/search/?api=1&query=Three%20Field%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [三共梅田ビル](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E5%85%B1%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **3F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サイゼリヤ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%A4%E3%82%BC%E3%83%AA%E3%83%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [松田ビル](https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鳴門鯛焼本舗](https://www.google.com/maps/search/?api=1&query=%E9%B3%B4%E9%96%80%E9%AF%9B%E7%84%BC%E6%9C%AC%E8%88%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田センタービル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [シログチビル](https://www.google.com/maps/search/?api=1&query=%E3%82%B7%E3%83%AD%E3%82%B0%E3%83%81%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ベトナム酒場 ビアホイ](https://www.google.com/maps/search/?api=1&query=%E3%83%99%E3%83%88%E3%83%8A%E3%83%A0%E9%85%92%E5%A0%B4%20%E3%83%93%E3%82%A2%E3%83%9B%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [名古屋銀行 大阪ビル](https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スギ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AE%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [新山本ビル](https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E5%B1%B1%E6%9C%AC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [CoDeli](https://www.google.com/maps/search/?api=1&query=CoDeli%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日進ビル](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E9%80%B2%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ラッキービル](https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%83%83%E3%82%AD%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [コメダ珈琲店](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%A1%E3%83%80%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [CIビル](https://www.google.com/maps/search/?api=1&query=CI%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [テング酒場](https://www.google.com/maps/search/?api=1&query=%E3%83%86%E3%83%B3%E3%82%B0%E9%85%92%E5%A0%B4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ナンリビル](https://www.google.com/maps/search/?api=1&query=%E3%83%8A%E3%83%B3%E3%83%AA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [VIVA HAUS](https://www.google.com/maps/search/?api=1&query=VIVA%20HAUS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [アパホテル&リゾート 大阪梅田駅タワー](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%91%E3%83%9B%E3%83%86%E3%83%AB%26%E3%83%AA%E3%82%BE%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E9%A7%85%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ローソン](https://www.google.com/maps/search/?api=1&query=%E3%83%AD%E3%83%BC%E3%82%BD%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [平田第二レジャービル](https://www.google.com/maps/search/?api=1&query=%E5%B9%B3%E7%94%B0%E7%AC%AC%E4%BA%8C%E3%83%AC%E3%82%B8%E3%83%A3%E3%83%BC%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鉄鍋餃子](https://www.google.com/maps/search/?api=1&query=%E9%89%84%E9%8D%8B%E9%A4%83%E5%AD%90%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [はつ根ビル](https://www.google.com/maps/search/?api=1&query=%E3%81%AF%E3%81%A4%E6%A0%B9%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [マグシェ](https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%B0%E3%82%B7%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [GOTS 5](https://www.google.com/maps/search/?api=1&query=GOTS%205%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [博多女](https://www.google.com/maps/search/?api=1&query=%E5%8D%9A%E5%A4%9A%E5%A5%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [モギビル](https://www.google.com/maps/search/?api=1&query=%E3%83%A2%E3%82%AE%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [PUB TAMAMITSU](https://www.google.com/maps/search/?api=1&query=PUB%20TAMAMITSU%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [レイソル曽根崎](https://www.google.com/maps/search/?api=1&query=%E3%83%AC%E3%82%A4%E3%82%BD%E3%83%AB%E6%9B%BD%E6%A0%B9%E5%B4%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ふぐ天神](https://www.google.com/maps/search/?api=1&query=%E3%81%B5%E3%81%90%E5%A4%A9%E7%A5%9E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [エンジェルビル](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%83%B3%E3%82%B8%E3%82%A7%E3%83%AB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [地鶏網焼Shu](https://www.google.com/maps/search/?api=1&query=%E5%9C%B0%E9%B6%8F%E7%B6%B2%E7%84%BCShu%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [曽根崎ムーンビル](https://www.google.com/maps/search/?api=1&query=%E6%9B%BD%E6%A0%B9%E5%B4%8E%E3%83%A0%E3%83%BC%E3%83%B3%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [天すし](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E3%81%99%E3%81%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ニュー ミュンヘン](https://www.google.com/maps/search/?api=1&query=%E3%83%8B%E3%83%A5%E3%83%BC%20%E3%83%9F%E3%83%A5%E3%83%B3%E3%83%98%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [天神 蛸八](https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E7%A5%9E%20%E8%9B%B8%E5%85%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田パルビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%83%91%E3%83%AB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **4F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [大阪日興ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%97%A5%E8%88%88%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B2**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サンシャイン](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%82%B7%E3%83%A3%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)
- **B1**（0 間）通道：地下通道網；連接器：這層沒有區塊
  （沒有店）

### [HEP NAVIO](https://www.google.com/maps/search/?api=1&query=HEP%20NAVIO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [会津屋](https://www.google.com/maps/search/?api=1&query=%E4%BC%9A%E6%B4%A5%E5%B1%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ナベルホンジョウ](https://www.google.com/maps/search/?api=1&query=%E3%83%8A%E3%83%99%E3%83%AB%E3%83%9B%E3%83%B3%E3%82%B8%E3%83%A7%E3%82%A6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [スギ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%AE%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [蛸之徹](https://www.google.com/maps/search/?api=1&query=%E8%9B%B8%E4%B9%8B%E5%BE%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [蛸之徹](https://www.google.com/maps/search/?api=1&query=%E8%9B%B8%E4%B9%8B%E5%BE%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [D.D. HOUSE](https://www.google.com/maps/search/?api=1&query=D.D.%20HOUSE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [大衆酒場 はち](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A1%86%E9%85%92%E5%A0%B4%20%E3%81%AF%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ゼネラルビル](https://www.google.com/maps/search/?api=1&query=%E3%82%BC%E3%83%8D%E3%83%A9%E3%83%AB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [中崎町整骨院](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E5%B4%8E%E7%94%BA%E6%95%B4%E9%AA%A8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [アバンタント 堂島](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%83%90%E3%83%B3%E3%82%BF%E3%83%B3%E3%83%88%20%E5%A0%82%E5%B3%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Salón de México](https://www.google.com/maps/search/?api=1&query=Sal%C3%B3n%20de%20M%C3%A9xico%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [南館 ゲートタワー](https://www.google.com/maps/search/?api=1&query=%E5%8D%97%E9%A4%A8%20%E3%82%B2%E3%83%BC%E3%83%88%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ナイキ ウメダ](https://www.google.com/maps/search/?api=1&query=%E3%83%8A%E3%82%A4%E3%82%AD%20%E3%82%A6%E3%83%A1%E3%83%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [うめきたグリーンプレイス](https://www.google.com/maps/search/?api=1&query=%E3%81%86%E3%82%81%E3%81%8D%E3%81%9F%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%B3%E3%83%97%E3%83%AC%E3%82%A4%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（0 間）通道：地下通道網；連接器：這層沒有區塊
  （沒有店）
- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ミスタードーナツ](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%89%E3%83%BC%E3%83%8A%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [京阪堂島ビル](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E9%98%AA%E5%A0%82%E5%B3%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Fromage](https://www.google.com/maps/search/?api=1&query=Fromage%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [鈴木ビル](https://www.google.com/maps/search/?api=1&query=%E9%88%B4%E6%9C%A8%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [seeed](https://www.google.com/maps/search/?api=1&query=seeed%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [虎寿司](https://www.google.com/maps/search/?api=1&query=%E8%99%8E%E5%AF%BF%E5%8F%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [サーモンLabo](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%BC%E3%83%A2%E3%83%B3Labo%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [フレンドビル](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%83%AC%E3%83%B3%E3%83%89%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **5F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ベリーベリーフィジー](https://www.google.com/maps/search/?api=1&query=%E3%83%99%E3%83%AA%E3%83%BC%E3%83%99%E3%83%AA%E3%83%BC%E3%83%95%E3%82%A3%E3%82%B8%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [長瀧ビル](https://www.google.com/maps/search/?api=1&query=%E9%95%B7%E7%80%A7%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Fix](https://www.google.com/maps/search/?api=1&query=Fix%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [三宅製氷営業所](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E5%AE%85%E8%A3%BD%E6%B0%B7%E5%96%B6%E6%A5%AD%E6%89%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [豚そば月や](https://www.google.com/maps/search/?api=1&query=%E8%B1%9A%E3%81%9D%E3%81%B0%E6%9C%88%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [正龍アセット北新地ビル](https://www.google.com/maps/search/?api=1&query=%E6%AD%A3%E9%BE%8D%E3%82%A2%E3%82%BB%E3%83%83%E3%83%88%E5%8C%97%E6%96%B0%E5%9C%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Sweets Terrace](https://www.google.com/maps/search/?api=1&query=Sweets%20Terrace%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [Four Season 7](https://www.google.com/maps/search/?api=1&query=Four%20Season%207%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [しょうち](https://www.google.com/maps/search/?api=1&query=%E3%81%97%E3%82%87%E3%81%86%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [京富ビル](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E5%AF%8C%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [エム・タナカ梅田ビル](https://www.google.com/maps/search/?api=1&query=%E3%82%A8%E3%83%A0%E3%83%BB%E3%82%BF%E3%83%8A%E3%82%AB%E6%A2%85%E7%94%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [Sina Cova](https://www.google.com/maps/search/?api=1&query=Sina%20Cova%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田東ビル（旧第八新興ビル）](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E6%9D%B1%E3%83%93%E3%83%AB%EF%BC%88%E6%97%A7%E7%AC%AC%E5%85%AB%E6%96%B0%E8%88%88%E3%83%93%E3%83%AB%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [まれん](https://www.google.com/maps/search/?api=1&query=%E3%81%BE%E3%82%8C%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [山本 ビル](https://www.google.com/maps/search/?api=1&query=%E5%B1%B1%E6%9C%AC%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [信州そば御岳さん](https://www.google.com/maps/search/?api=1&query=%E4%BF%A1%E5%B7%9E%E3%81%9D%E3%81%B0%E5%BE%A1%E5%B2%B3%E3%81%95%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [西阪急ビル](https://www.google.com/maps/search/?api=1&query=%E8%A5%BF%E9%98%AA%E6%80%A5%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [なの花薬局](https://www.google.com/maps/search/?api=1&query=%E3%81%AA%E3%81%AE%E8%8A%B1%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田パシフィックビルディング](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%83%91%E3%82%B7%E3%83%95%E3%82%A3%E3%83%83%E3%82%AF%E3%83%93%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ACCEA CAFÉ](https://www.google.com/maps/search/?api=1&query=ACCEA%20CAF%C3%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [日宝堂島センター](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E5%AE%9D%E5%A0%82%E5%B3%B6%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [めはり屋文左ヱ門](https://www.google.com/maps/search/?api=1&query=%E3%82%81%E3%81%AF%E3%82%8A%E5%B1%8B%E6%96%87%E5%B7%A6%E3%83%B1%E9%96%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島リンデンビル](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%83%AA%E3%83%B3%E3%83%87%E3%83%B3%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [CHINESE BISTRO 明翔](https://www.google.com/maps/search/?api=1&query=CHINESE%20BISTRO%20%E6%98%8E%E7%BF%94%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [第三サウスビル](https://www.google.com/maps/search/?api=1&query=%E7%AC%AC%E4%B8%89%E3%82%B5%E3%82%A6%E3%82%B9%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [和牛割烹穐山](https://www.google.com/maps/search/?api=1&query=%E5%92%8C%E7%89%9B%E5%89%B2%E7%83%B9%E7%A9%90%E5%B1%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [堂島 上 ビル](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%20%E4%B8%8A%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [くすりのライフライン](https://www.google.com/maps/search/?api=1&query=%E3%81%8F%E3%81%99%E3%82%8A%E3%81%AE%E3%83%A9%E3%82%A4%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ブリーゼタワー](https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%AA%E3%83%BC%E3%82%BC%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [TATRAS](https://www.google.com/maps/search/?api=1&query=TATRAS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [千代田ビル西別館](https://www.google.com/maps/search/?api=1&query=%E5%8D%83%E4%BB%A3%E7%94%B0%E3%83%93%E3%83%AB%E8%A5%BF%E5%88%A5%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [さかなやいぬい](https://www.google.com/maps/search/?api=1&query=%E3%81%95%E3%81%8B%E3%81%AA%E3%82%84%E3%81%84%E3%81%AC%E3%81%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [水野ビル（OSM way 181068614）](https://www.google.com/maps/search/?api=1&query=%E6%B0%B4%E9%87%8E%E3%83%93%E3%83%AB%EF%BC%88OSM%20way%20181068614%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **2F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [#grid.](https://www.google.com/maps/search/?api=1&query=%23grid.%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [上島ビル](https://www.google.com/maps/search/?api=1&query=%E4%B8%8A%E5%B3%B6%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [KENZO ESTATE](https://www.google.com/maps/search/?api=1&query=KENZO%20ESTATE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [ポネール ビル](https://www.google.com/maps/search/?api=1&query=%E3%83%9D%E3%83%8D%E3%83%BC%E3%83%AB%20%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [鮨仙酢](https://www.google.com/maps/search/?api=1&query=%E9%AE%A8%E4%BB%99%E9%85%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田DTタワー](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0DT%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **B1**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [ダイソー](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%BD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### [梅田アスカビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%A2%E3%82%B9%E3%82%AB%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

- **1F**（1 間）通道：只有卡片；連接器：這層沒有區塊
  [宅急便センター](https://www.google.com/maps/search/?api=1&query=%E5%AE%85%E6%80%A5%E4%BE%BF%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

### 地下街・車站・通道區塊（沒有對應建物店家）

- [ホワイティうめだ](https://www.google.com/maps/search/?api=1&query=%E3%83%9B%E3%83%AF%E3%82%A4%E3%83%86%E3%82%A3%E3%81%86%E3%82%81%E3%81%A0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`whity-b1`）通道：地下通道網；連接器 `c01` 坡道（未核對）、`c02` 坡道（未核對）、`c07` 通道（未核對）、`c11` 通道（未核對）、`c13` 電梯（未核對）、`c30` 電梯（未核對）、`g07` 通道（推測）、`g08` 通道（推測）
- [ディアモール大阪](https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A3%E3%82%A2%E3%83%A2%E3%83%BC%E3%83%AB%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`diamor-b1`）通道：地下通道網；連接器 `c04` 坡道（未核對）、`c05` 坡道（未核對）、`c10` 通道（未核對）、`c11` 通道（未核對）、`c12` 通道（未核對）、`g01` 通道（未核對）、`g02` 通道（桌面核對）、`g03` 通道（未核對）、`g04` 通道（桌面核對）
- [JR北新地駅](https://www.google.com/maps/search/?api=1&query=JR%E5%8C%97%E6%96%B0%E5%9C%B0%E9%A7%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`kitashinchi-b1`）通道：地下通道網；連接器 `c05` 坡道（未核對）、`c06` 坡道（未核對）、`c08` 電梯（未核對）、`c09` 電梯（未核對）、`c10` 通道（未核對）、`c22` 樓梯（未核對）、`c23` 坡道（未核對）
- [御堂筋線梅田駅 南改札付近の通路](https://www.google.com/maps/search/?api=1&query=%E5%BE%A1%E5%A0%82%E7%AD%8B%E7%B7%9A%E6%A2%85%E7%94%B0%E9%A7%85%20%E5%8D%97%E6%94%B9%E6%9C%AD%E4%BB%98%E8%BF%91%E3%81%AE%E9%80%9A%E8%B7%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`midosuji-south-b1`）通道：地下通道網；連接器 `c01` 坡道（未核對）、`c03` 通道（未核對）、`c15` 電梯（未核對）、`c16` 電梯（未核對）
- [谷町線東梅田駅 各改札への通路](https://www.google.com/maps/search/?api=1&query=%E8%B0%B7%E7%94%BA%E7%B7%9A%E6%9D%B1%E6%A2%85%E7%94%B0%E9%A7%85%20%E5%90%84%E6%94%B9%E6%9C%AD%E3%81%B8%E3%81%AE%E9%80%9A%E8%B7%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`tanimachi-gates-b1`）通道：地下通道網；連接器 `c02` 坡道（未核對）、`c14` 電梯（未核對）、`g05` 通道（桌面核對）、`c36` 樓梯（未核對）
- [阪神百貨店東側の通路](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E7%99%BE%E8%B2%A8%E5%BA%97%E6%9D%B1%E5%81%B4%E3%81%AE%E9%80%9A%E8%B7%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`hanshin-east-passage-b1`）通道：只有區塊（沒有畫通道）；連接器 `c03` 通道（未核對）、`c04` 坡道（未核對）
- [四つ橋線西梅田駅 南改札前](https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E3%81%A4%E6%A9%8B%E7%B7%9A%E8%A5%BF%E6%A2%85%E7%94%B0%E9%A7%85%20%E5%8D%97%E6%94%B9%E6%9C%AD%E5%89%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`nishi-umeda-b1`）通道：地下通道網；連接器 `c06` 坡道（未核對）、`c20` 樓梯（桌面核對）、`g06` 樓梯（桌面核對）
- [阪急百貨店への通路](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E7%99%BE%E8%B2%A8%E5%BA%97%E3%81%B8%E3%81%AE%E9%80%9A%E8%B7%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`hankyu-dept-passage-b1`）通道：只有區塊（沒有畫通道）；連接器 `c07` 通道（未核對）
- [地上](https://www.google.com/maps/search/?api=1&query=%E5%9C%B0%E4%B8%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) 1F（`ground`）通道：只有區塊（沒有畫通道）；連接器 `c08` 電梯（未核對）、`c09` 電梯（未核對）、`c13` 電梯（未核對）、`c14` 電梯（未核對）、`c15` 電梯（未核對）、`c30` 電梯（未核對）、`c35` 電梯（未核對）、`w04` 通道（未核對）、`w08` 通道（未核對）、`w12` 通道（未核對）、`w16` 通道（未核對）、`w19` 通道（未核對）、`w35` 通道（未核對）、`x05` 電梯（未核對）
- [阪神大阪梅田駅 東口](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E9%A7%85%20%E6%9D%B1%E5%8F%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B2（`hanshin-east-b2`）通道：只有區塊（沒有畫通道）；連接器 `c16` 電梯（未核對）
- [大丸梅田前の地下通路（JR大阪駅コンコース方面）](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E4%B8%B8%E6%A2%85%E7%94%B0%E5%89%8D%E3%81%AE%E5%9C%B0%E4%B8%8B%E9%80%9A%E8%B7%AF%EF%BC%88JR%E5%A4%A7%E9%98%AA%E9%A7%85%E3%82%B3%E3%83%B3%E3%82%B3%E3%83%BC%E3%82%B9%E6%96%B9%E9%9D%A2%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`daimaru-front-passage-b1`）通道：地下通道網；連接器 `c12` 通道（未核對）、`c26` 通道（未核對）
- [御堂筋線梅田駅 北改札前](https://www.google.com/maps/search/?api=1&query=%E5%BE%A1%E5%A0%82%E7%AD%8B%E7%B7%9A%E6%A2%85%E7%94%B0%E9%A7%85%20%E5%8C%97%E6%94%B9%E6%9C%AD%E5%89%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`midosuji-north-b1`）通道：只有區塊（沒有畫通道）；連接器 `c33` 坡道（未核對）、`c34` 電梯（未核對）、`c35` 電梯（未核對）、`g09` 通道（未核對）、`x03` 電梯（未核對）
- [ヨドバシ梅田タワー周りの上空デッキ](https://www.google.com/maps/search/?api=1&query=%E3%83%A8%E3%83%89%E3%83%90%E3%82%B7%E6%A2%85%E7%94%B0%E3%82%BF%E3%83%AF%E3%83%BC%E5%91%A8%E3%82%8A%E3%81%AE%E4%B8%8A%E7%A9%BA%E3%83%87%E3%83%83%E3%82%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) 2F（`yodobashi-deck-2f`）通道：只有區塊（沒有畫通道）；連接器 `x03` 電梯（未核對）、`x04` 通道（未核對）、`x05` 電梯（未核對）

### 地下通道上的店（不屬於任何建物，172 間）

[大丸](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E4%B8%B8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鶴橋風月](https://www.google.com/maps/search/?api=1&query=%E9%B6%B4%E6%A9%8B%E9%A2%A8%E6%9C%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ドトールコーヒーショップ](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%88%E3%83%BC%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×4、[花柳](https://www.google.com/maps/search/?api=1&query=%E8%8A%B1%E6%9F%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[青森・岩手えぇもん](https://www.google.com/maps/search/?api=1&query=%E9%9D%92%E6%A3%AE%E3%83%BB%E5%B2%A9%E6%89%8B%E3%81%88%E3%81%87%E3%82%82%E3%82%93%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[KiddyLand Osaka Umeda](https://www.google.com/maps/search/?api=1&query=KiddyLand%20Osaka%20Umeda%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[時計修理工房](https://www.google.com/maps/search/?api=1&query=%E6%99%82%E8%A8%88%E4%BF%AE%E7%90%86%E5%B7%A5%E6%88%BF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HARBS](https://www.google.com/maps/search/?api=1&query=HARBS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Medi+マツキヨ](https://www.google.com/maps/search/?api=1&query=Medi%2B%E3%83%9E%E3%83%84%E3%82%AD%E3%83%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[星乃珈琲店](https://www.google.com/maps/search/?api=1&query=%E6%98%9F%E4%B9%83%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Enchante](https://www.google.com/maps/search/?api=1&query=Enchante%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[タリーズコーヒー](https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%83%AA%E3%83%BC%E3%82%BA%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[京都勝牛](https://www.google.com/maps/search/?api=1&query=%E4%BA%AC%E9%83%BD%E5%8B%9D%E7%89%9B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大衆酒場ぎふや](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A1%86%E9%85%92%E5%A0%B4%E3%81%8E%E3%81%B5%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[永井古書店](https://www.google.com/maps/search/?api=1&query=%E6%B0%B8%E4%BA%95%E5%8F%A4%E6%9B%B8%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[すし渡](https://www.google.com/maps/search/?api=1&query=%E3%81%99%E3%81%97%E6%B8%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヴィ・ド・フランス](https://www.google.com/maps/search/?api=1&query=%E3%83%B4%E3%82%A3%E3%83%BB%E3%83%89%E3%83%BB%E3%83%95%E3%83%A9%E3%83%B3%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[JINS](https://www.google.com/maps/search/?api=1&query=JINS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サンマルクカフェ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%83%9E%E3%83%AB%E3%82%AF%E3%82%AB%E3%83%95%E3%82%A7%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゼッテリア](https://www.google.com/maps/search/?api=1&query=%E3%82%BC%E3%83%83%E3%83%86%E3%83%AA%E3%82%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[直福](https://www.google.com/maps/search/?api=1&query=%E7%9B%B4%E7%A6%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ファミリーマート](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%83%9E%E3%83%BC%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×3、[ピヨ](https://www.google.com/maps/search/?api=1&query=%E3%83%94%E3%83%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[鳥貴族](https://www.google.com/maps/search/?api=1&query=%E9%B3%A5%E8%B2%B4%E6%97%8F%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅田ジュースコーナー](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%B8%E3%83%A5%E3%83%BC%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%8A%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Tools](https://www.google.com/maps/search/?api=1&query=Tools%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ザ シティ ベーカリー](https://www.google.com/maps/search/?api=1&query=%E3%82%B6%20%E3%82%B7%E3%83%86%E3%82%A3%20%E3%83%99%E3%83%BC%E3%82%AB%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ヨドバシカメラ](https://www.google.com/maps/search/?api=1&query=%E3%83%A8%E3%83%89%E3%83%90%E3%82%B7%E3%82%AB%E3%83%A1%E3%83%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ピッコロカリー](https://www.google.com/maps/search/?api=1&query=%E3%83%94%E3%83%83%E3%82%B3%E3%83%AD%E3%82%AB%E3%83%AA%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[騒豆花](https://www.google.com/maps/search/?api=1&query=%E9%A8%92%E8%B1%86%E8%8A%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[無印良品](https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ケユカ](https://www.google.com/maps/search/?api=1&query=%E3%82%B1%E3%83%A6%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[トイレ](https://www.google.com/maps/search/?api=1&query=%E3%83%88%E3%82%A4%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×6、[阪急うめだ本店](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%81%86%E3%82%81%E3%81%A0%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[立呑み たに](https://www.google.com/maps/search/?api=1&query=%E7%AB%8B%E5%91%91%E3%81%BF%20%E3%81%9F%E3%81%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[屋台餃子 あらき](https://www.google.com/maps/search/?api=1&query=%E5%B1%8B%E5%8F%B0%E9%A4%83%E5%AD%90%20%E3%81%82%E3%82%89%E3%81%8D%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[丼丼亭](https://www.google.com/maps/search/?api=1&query=%E4%B8%BC%E4%B8%BC%E4%BA%AD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[魚 de バール ウオチカ。](https://www.google.com/maps/search/?api=1&query=%E9%AD%9A%20de%20%E3%83%90%E3%83%BC%E3%83%AB%20%E3%82%A6%E3%82%AA%E3%83%81%E3%82%AB%E3%80%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[すし酒場 さしす](https://www.google.com/maps/search/?api=1&query=%E3%81%99%E3%81%97%E9%85%92%E5%A0%B4%20%E3%81%95%E3%81%97%E3%81%99%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[串かつだるま](https://www.google.com/maps/search/?api=1&query=%E4%B8%B2%E3%81%8B%E3%81%A4%E3%81%A0%E3%82%8B%E3%81%BE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[牛たん焼き 仙台 辺見](https://www.google.com/maps/search/?api=1&query=%E7%89%9B%E3%81%9F%E3%82%93%E7%84%BC%E3%81%8D%20%E4%BB%99%E5%8F%B0%20%E8%BE%BA%E8%A6%8B%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[オリヒカ](https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%83%AA%E3%83%92%E3%82%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ミスタードーナツ](https://www.google.com/maps/search/?api=1&query=%E3%83%9F%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%89%E3%83%BC%E3%83%8A%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[オーエスドラッグ](https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%83%BC%E3%82%A8%E3%82%B9%E3%83%89%E3%83%A9%E3%83%83%E3%82%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[とりば](https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%8A%E3%81%B0%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゆかり](https://www.google.com/maps/search/?api=1&query=%E3%82%86%E3%81%8B%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[スターバックス](https://www.google.com/maps/search/?api=1&query=%E3%82%B9%E3%82%BF%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Holly's Cafe](https://www.google.com/maps/search/?api=1&query=Holly%27s%20Cafe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[フジオ珈琲](https://www.google.com/maps/search/?api=1&query=%E3%83%95%E3%82%B8%E3%82%AA%E7%8F%88%E7%90%B2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[すし金](https://www.google.com/maps/search/?api=1&query=%E3%81%99%E3%81%97%E9%87%91%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Antico Caffè](https://www.google.com/maps/search/?api=1&query=Antico%20Caff%C3%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PREMIUM 播鳥](https://www.google.com/maps/search/?api=1&query=PREMIUM%20%E6%92%AD%E9%B3%A5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[HUONG SEN](https://www.google.com/maps/search/?api=1&query=HUONG%20SEN%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[吉野家](https://www.google.com/maps/search/?api=1&query=%E5%90%89%E9%87%8E%E5%AE%B6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[都由](https://www.google.com/maps/search/?api=1&query=%E9%83%BD%E7%94%B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[みつぼしや](https://www.google.com/maps/search/?api=1&query=%E3%81%BF%E3%81%A4%E3%81%BC%E3%81%97%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[三田製麺所](https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E7%94%B0%E8%A3%BD%E9%BA%BA%E6%89%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中央軒](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E5%A4%AE%E8%BB%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Perfect Suits FActory](https://www.google.com/maps/search/?api=1&query=Perfect%20Suits%20FActory%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[KIEFEL COFFEE](https://www.google.com/maps/search/?api=1&query=KIEFEL%20COFFEE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Leonidas](https://www.google.com/maps/search/?api=1&query=Leonidas%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[インデアンカレー](https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%B3%E3%83%87%E3%82%A2%E3%83%B3%E3%82%AB%E3%83%AC%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[new KOBE](https://www.google.com/maps/search/?api=1&query=new%20KOBE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[福井県の酒蔵](https://www.google.com/maps/search/?api=1&query=%E7%A6%8F%E4%BA%95%E7%9C%8C%E3%81%AE%E9%85%92%E8%94%B5%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Mr. Quickman](https://www.google.com/maps/search/?api=1&query=Mr.%20Quickman%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Daru食堂](https://www.google.com/maps/search/?api=1&query=Daru%E9%A3%9F%E5%A0%82%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[コクミン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%AF%E3%83%9F%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×4、[クックデリ御膳](https://www.google.com/maps/search/?api=1&query=%E3%82%AF%E3%83%83%E3%82%AF%E3%83%87%E3%83%AA%E5%BE%A1%E8%86%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ダイソー](https://www.google.com/maps/search/?api=1&query=%E3%83%80%E3%82%A4%E3%82%BD%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[東京油組総本店](https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E6%B2%B9%E7%B5%84%E7%B7%8F%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[J.market](https://www.google.com/maps/search/?api=1&query=J.market%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[あいち](https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%84%E3%81%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おらが蕎麦](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%82%89%E3%81%8C%E8%95%8E%E9%BA%A6%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[お酒の美術館](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E9%85%92%E3%81%AE%E7%BE%8E%E8%A1%93%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[浪花串カツ](https://www.google.com/maps/search/?api=1&query=%E6%B5%AA%E8%8A%B1%E4%B8%B2%E3%82%AB%E3%83%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Barber the GM](https://www.google.com/maps/search/?api=1&query=Barber%20the%20GM%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[かっぽうぎ](https://www.google.com/maps/search/?api=1&query=%E3%81%8B%E3%81%A3%E3%81%BD%E3%81%86%E3%81%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[おたからや](https://www.google.com/maps/search/?api=1&query=%E3%81%8A%E3%81%9F%E3%81%8B%E3%82%89%E3%82%84%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[KENFORD](https://www.google.com/maps/search/?api=1&query=KENFORD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[梅田もりわき骨盤鍼灸整骨院](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E3%82%82%E3%82%8A%E3%82%8F%E3%81%8D%E9%AA%A8%E7%9B%A4%E9%8D%BC%E7%81%B8%E6%95%B4%E9%AA%A8%E9%99%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TRARIUM](https://www.google.com/maps/search/?api=1&query=TRARIUM%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Buena.](https://www.google.com/maps/search/?api=1&query=Buena.%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[OZ](https://www.google.com/maps/search/?api=1&query=OZ%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ちぐさ](https://www.google.com/maps/search/?api=1&query=%E3%81%A1%E3%81%90%E3%81%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[中央コンタクト](https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E5%A4%AE%E3%82%B3%E3%83%B3%E3%82%BF%E3%82%AF%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[BigVision](https://www.google.com/maps/search/?api=1&query=BigVision%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[文字の店](https://www.google.com/maps/search/?api=1&query=%E6%96%87%E5%AD%97%E3%81%AE%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[じゃんぱら](https://www.google.com/maps/search/?api=1&query=%E3%81%98%E3%82%83%E3%82%93%E3%81%B1%E3%82%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[BREAK](https://www.google.com/maps/search/?api=1&query=BREAK%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[セブン銀行](https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%96%E3%83%B3%E9%8A%80%E8%A1%8C%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ココカラファイン](https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%82%B3%E3%82%AB%E3%83%A9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%B3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×3、[2417 Cafè apartment](https://www.google.com/maps/search/?api=1&query=2417%20Caf%C3%A8%20apartment%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[芋屋金次郎](https://www.google.com/maps/search/?api=1&query=%E8%8A%8B%E5%B1%8B%E9%87%91%E6%AC%A1%E9%83%8E%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Natural House](https://www.google.com/maps/search/?api=1&query=Natural%20House%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Dr. stretch](https://www.google.com/maps/search/?api=1&query=Dr.%20stretch%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PatSat](https://www.google.com/maps/search/?api=1&query=PatSat%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[MISTER MINIT](https://www.google.com/maps/search/?api=1&query=MISTER%20MINIT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[アカカベ薬局](https://www.google.com/maps/search/?api=1&query=%E3%82%A2%E3%82%AB%E3%82%AB%E3%83%99%E8%96%AC%E5%B1%80%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[QBハウス](https://www.google.com/maps/search/?api=1&query=QB%E3%83%8F%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[がんこ魚美酒進](https://www.google.com/maps/search/?api=1&query=%E3%81%8C%E3%82%93%E3%81%93%E9%AD%9A%E7%BE%8E%E9%85%92%E9%80%B2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[釣宿酒場マヅメ](https://www.google.com/maps/search/?api=1&query=%E9%87%A3%E5%AE%BF%E9%85%92%E5%A0%B4%E3%83%9E%E3%83%85%E3%83%A1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[日本料理しゃぶ禅](https://www.google.com/maps/search/?api=1&query=%E6%97%A5%E6%9C%AC%E6%96%99%E7%90%86%E3%81%97%E3%82%83%E3%81%B6%E7%A6%85%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Kirby's Pupupu Market Umeda](https://www.google.com/maps/search/?api=1&query=Kirby%27s%20Pupupu%20Market%20Umeda%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[KASHIYAMA](https://www.google.com/maps/search/?api=1&query=KASHIYAMA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[卑弥呼](https://www.google.com/maps/search/?api=1&query=%E5%8D%91%E5%BC%A5%E5%91%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ITAL STYLE](https://www.google.com/maps/search/?api=1&query=ITAL%20STYLE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[PAL'LAS PALACE](https://www.google.com/maps/search/?api=1&query=PAL%27LAS%20PALACE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[DoCLASSE](https://www.google.com/maps/search/?api=1&query=DoCLASSE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TEA18](https://www.google.com/maps/search/?api=1&query=TEA18%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[TO THE HERBS](https://www.google.com/maps/search/?api=1&query=TO%20THE%20HERBS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[信州そば処そじ坊](https://www.google.com/maps/search/?api=1&query=%E4%BF%A1%E5%B7%9E%E3%81%9D%E3%81%B0%E5%87%A6%E3%81%9D%E3%81%98%E5%9D%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[VIS](https://www.google.com/maps/search/?api=1&query=VIS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LAKOLE](https://www.google.com/maps/search/?api=1&query=LAKOLE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[FRAMeWORK](https://www.google.com/maps/search/?api=1&query=FRAMeWORK%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[bourree](https://www.google.com/maps/search/?api=1&query=bourree%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[With Green](https://www.google.com/maps/search/?api=1&query=With%20Green%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ROPÉ PICNIC](https://www.google.com/maps/search/?api=1&query=ROP%C3%89%20PICNIC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[GINZA GlobalStyle](https://www.google.com/maps/search/?api=1&query=GINZA%20GlobalStyle%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Desigual.](https://www.google.com/maps/search/?api=1&query=Desigual.%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[DIANA](https://www.google.com/maps/search/?api=1&query=DIANA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[musi-vege+cafe](https://www.google.com/maps/search/?api=1&query=musi-vege%2Bcafe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[サブウェイ](https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%96%E3%82%A6%E3%82%A7%E3%82%A4%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)×2、[玄品](https://www.google.com/maps/search/?api=1&query=%E7%8E%84%E5%93%81%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ふぐ好](https://www.google.com/maps/search/?api=1&query=%E3%81%B5%E3%81%90%E5%A5%BD%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[成城石井](https://www.google.com/maps/search/?api=1&query=%E6%88%90%E5%9F%8E%E7%9F%B3%E4%BA%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[たこ八](https://www.google.com/maps/search/?api=1&query=%E3%81%9F%E3%81%93%E5%85%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[3COINS](https://www.google.com/maps/search/?api=1&query=3COINS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Build](https://www.google.com/maps/search/?api=1&query=Build%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[堀内果実園](https://www.google.com/maps/search/?api=1&query=%E5%A0%80%E5%86%85%E6%9E%9C%E5%AE%9F%E5%9C%92%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[le.coeur blanc](https://www.google.com/maps/search/?api=1&query=le.coeur%20blanc%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[fini](https://www.google.com/maps/search/?api=1&query=fini%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[宝くじ](https://www.google.com/maps/search/?api=1&query=%E5%AE%9D%E3%81%8F%E3%81%98%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[WWS](https://www.google.com/maps/search/?api=1&query=WWS%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Coquelicot](https://www.google.com/maps/search/?api=1&query=Coquelicot%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Heartdance](https://www.google.com/maps/search/?api=1&query=Heartdance%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ゾフ](https://www.google.com/maps/search/?api=1&query=%E3%82%BE%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[clear](https://www.google.com/maps/search/?api=1&query=clear%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Samansa Mos2](https://www.google.com/maps/search/?api=1&query=Samansa%20Mos2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[LIB](https://www.google.com/maps/search/?api=1&query=LIB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ATLIER ALBION](https://www.google.com/maps/search/?api=1&query=ATLIER%20ALBION%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[RANDA](https://www.google.com/maps/search/?api=1&query=RANDA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ACE](https://www.google.com/maps/search/?api=1&query=ACE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Gready Brilliant](https://www.google.com/maps/search/?api=1&query=Gready%20Brilliant%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[tutu anna](https://www.google.com/maps/search/?api=1&query=tutu%20anna%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[shop in](https://www.google.com/maps/search/?api=1&query=shop%20in%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Twelve Agenda](https://www.google.com/maps/search/?api=1&query=Twelve%20Agenda%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[ROSSO](https://www.google.com/maps/search/?api=1&query=ROSSO%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Godiva café](https://www.google.com/maps/search/?api=1&query=Godiva%20caf%C3%A9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CocoLe](https://www.google.com/maps/search/?api=1&query=CocoLe%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[CHARLES & KEITH](https://www.google.com/maps/search/?api=1&query=CHARLES%20%26%20KEITH%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[Histoire](https://www.google.com/maps/search/?api=1&query=Histoire%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[陸カフェfika](https://www.google.com/maps/search/?api=1&query=%E9%99%B8%E3%82%AB%E3%83%95%E3%82%A7fika%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[りくろーおじさんの店](https://www.google.com/maps/search/?api=1&query=%E3%82%8A%E3%81%8F%E3%82%8D%E3%83%BC%E3%81%8A%E3%81%98%E3%81%95%E3%82%93%E3%81%AE%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)、[大阪泉佐野港 活鮨](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%B3%89%E4%BD%90%E9%87%8E%E6%B8%AF%20%E6%B4%BB%E9%AE%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)

## 第 2 部分　還沒找到

### A　PLAN.md 研究表的 10 棟（2026-12-04 查過，沒有可引用的來源）

- [ハービスENT](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%93%E3%82%B9ENT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：Joined to the stations by underground passage (Wikipedia ja), floor not stated. Not written: no floor （查過：Hanshin station map PDF, Osaka City umeda05-2, Wikipedia ja; herbis.jp did not open）
- [阪急グランドビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：Nothing new （查過：Wikipedia ja; office.hankyu-hanshin.co.jp and hankyu32.hankyu.co.jp did not open）
- [NU茶屋町](https://www.google.com/maps/search/?api=1&query=NU%E8%8C%B6%E5%B1%8B%E7%94%BA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found （查過：Wikipedia ja, Osaka City umeda02-1, web search; nu-chayamachi.com did not open）
- [ギャザ阪急 (阪急ターミナルビル)](https://www.google.com/maps/search/?api=1&query=%E3%82%AE%E3%83%A3%E3%82%B6%E9%98%AA%E6%80%A5%20%28%E9%98%AA%E6%80%A5%E3%82%BF%E3%83%BC%E3%83%9F%E3%83%8A%E3%83%AB%E3%83%93%E3%83%AB%29%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：B1 to the north gate by elevator ⑤ and an underground passage: already in the data as `c34`. Nothing names ギャザ阪急 （查過：Osaka City umeda04-3, umeda04-1, umeda02-1, Wikipedia ja）
- [梅田楽天地ビル](https://www.google.com/maps/search/?api=1&query=%E6%A2%85%E7%94%B0%E6%A5%BD%E5%A4%A9%E5%9C%B0%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found （查過：web search, Osaka City umeda05-1）
- [堂島アーバンライフ](https://www.google.com/maps/search/?api=1&query=%E5%A0%82%E5%B3%B6%E3%82%A2%E3%83%BC%E3%83%90%E3%83%B3%E3%83%A9%E3%82%A4%E3%83%95%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found （查過：web search, Osaka City umeda05-2）
- [EXCEL UMEDA](https://www.google.com/maps/search/?api=1&query=EXCEL%20UMEDA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found; the building was not identified （查過：web search）
- [ACTⅢ](https://www.google.com/maps/search/?api=1&query=ACT%E2%85%A2%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found; the building was not identified （查過：web search）
- [GUILDビル](https://www.google.com/maps/search/?api=1&query=GUILD%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found; the building was not identified （查過：web search）
- [阪急芝田町ビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E8%8A%9D%E7%94%B0%E7%94%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：No statement found （查過：web search, Osaka City umeda02-1 and umeda02-2）

### B　`unplaced`：有來源的說法，但放不到任何區塊（19 項）

- [大阪駅前第4ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 谷町線東梅田駅：地下鉄東梅田とはビルと直結。南改札口より徒歩約1分。階は書かれていない（`ekimae4-official`）
- [大阪駅前ビル（第1〜第4）](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E3%83%93%E3%83%AB%EF%BC%88%E7%AC%AC1%E3%80%9C%E7%AC%AC4%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 地下通路（ディアモール大阪など）：駅前ビルは地下通路と各ビルの地下2階で直結と書かれている。どのビルのどの位置かは書かれていない（`wikipedia-ja-ekimae`）
- [大阪駅前第4ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ディアモール大阪：第4ビルとディアモール大阪は通じていると書かれている。階は書かれていない（`wikipedia-ja-ekimae`）
- [大阪駅前第1ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC1%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 四つ橋線西梅田駅：階段だけだと人の流れは第1ビル地下2階へ向かうと書かれている。地下2階側の接続の形は書かれていない（`wikipedia-ja-ekimae`）
- [大阪駅前ビル（第1〜第4）](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E3%83%93%E3%83%AB%EF%BC%88%E7%AC%AC1%E3%80%9C%E7%AC%AC4%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)：毎日0時から7時と正月三が日はビルが閉鎖されると書かれている（`wikipedia-ja-ekimae`）
- [JPタワー大阪 B1](https://www.google.com/maps/search/?api=1&query=JP%E3%82%BF%E3%83%AF%E3%83%BC%E5%A4%A7%E9%98%AA%20B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 西梅田地下歩行者道路 ガーデンアベニュー：地下1階でガーデンアベニューと接続と書かれている。ガーデンアベニューは当データにゾーンがない（`jptower-press-2024`）
- [阪急グランドビル](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ホワイティうめだ：接続口は2か所と書かれている。階と手段は書かれていない（`whity-evac-plan-2025`）
- [阪急三番街](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E4%B8%89%E7%95%AA%E8%A1%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ホワイティうめだ：接続口は3か所と書かれている。階は書かれていない（`whity-evac-plan-2025`）
- [大阪梅田ツインタワーズ・ノース / サウス](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E6%A2%85%E7%94%B0%E3%83%84%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%AF%E3%83%BC%E3%82%BA%E3%83%BB%E3%83%8E%E3%83%BC%E3%82%B9%20/%20%E3%82%B5%E3%82%A6%E3%82%B9%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ホワイティうめだ：接続口はそれぞれ1か所と書かれている。階は書かれていない（`whity-evac-plan-2025`）
- [阪急サン広場地下通り](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%82%B5%E3%83%B3%E5%BA%83%E5%A0%B4%E5%9C%B0%E4%B8%8B%E9%80%9A%E3%82%8A%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 御堂筋線梅田駅・ホワイティうめだ：阪急うめだ本店 地下1階の北側にあり、御堂筋線梅田駅とホワイティうめだをつなぐと書かれている（`hankyu-sun-hiroba`）
- [ヨドバシ梅田タワー](https://www.google.com/maps/search/?api=1&query=%E3%83%A8%E3%83%89%E3%83%90%E3%82%B7%E6%A2%85%E7%94%B0%E3%82%BF%E3%83%AF%E3%83%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 大阪駅・グランフロント大阪：歩行者デッキでつながり、地下1階・1階・2階レベルで移動できると書かれている。地下1階の相手は書かれていない（`impress-links-2019`）
- [ハービスENT](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%93%E3%82%B9ENT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 西梅田地下道・西梅田駅：ハービスENT は西梅田地下道と西梅田駅に接続、ハービスOSAKA は西梅田地下道に接続と書かれている。階は書かれていない（`osaka-city-taisaku`）
- [ハービスENT](https://www.google.com/maps/search/?api=1&query=%E3%83%8F%E3%83%BC%E3%83%93%E3%82%B9ENT%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 四つ橋線西梅田駅 出口4-A：出口4-A はハービスENT連絡口・ヒルトンプラザウエスト連絡口と書かれている（`osakametro-y11`）
- [阪急グランドビル B1](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89%E3%83%93%E3%83%AB%20B1%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 阪急サン広場地下通り：地下1階に阪急サン広場地下通りがあると書かれている。何とつながるかは書かれていない（`wikipedia-ja-sanbangai`）
- [HEPナビオ](https://www.google.com/maps/search/?api=1&query=HEP%E3%83%8A%E3%83%93%E3%82%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ホワイティうめだ：接続口は4か所と書かれている。階は書かれていない（`whity-evac-plan-2025`）
- [HEP FIVE](https://www.google.com/maps/search/?api=1&query=HEP%20FIVE%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ホワイティうめだ：市の地図は HEPファイブ前のホワイティを B1F と記す。ビル側の資料が B2 と呼ぶという未確認情報があり、g08 の階は未確定（`osaka-bf-umeda04`）
- [阪急三番街 北館](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E4%B8%89%E7%95%AA%E8%A1%97%20%E5%8C%97%E9%A4%A8%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 阪急三番街 南館：北館と南館は地下2階の連絡通路2本で結ばれ、地下1階にはないと書かれている。OSM の建物との対応が不明（`wikipedia-ja-sanbangai`）
- [大阪駅前第4ビル](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC4%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ ディアモール大阪・東梅田駅：第4ビルは両方の接続ビルに挙がっている。階は書かれていない（`osaka-city-taisaku`）
- [NU茶屋町・ギャザ阪急・梅田楽天地ビル・堂島アーバンライフ・EXCEL UMEDA・ACTⅢ・GUILDビル・阪急芝田町ビル](https://www.google.com/maps/search/?api=1&query=NU%E8%8C%B6%E5%B1%8B%E7%94%BA%E3%83%BB%E3%82%AE%E3%83%A3%E3%82%B6%E9%98%AA%E6%80%A5%E3%83%BB%E6%A2%85%E7%94%B0%E6%A5%BD%E5%A4%A9%E5%9C%B0%E3%83%93%E3%83%AB%E3%83%BB%E5%A0%82%E5%B3%B6%E3%82%A2%E3%83%BC%E3%83%90%E3%83%B3%E3%83%A9%E3%82%A4%E3%83%95%E3%83%BBEXCEL%20UMEDA%E3%83%BBACT%E2%85%A2%E3%83%BBGUILD%E3%83%93%E3%83%AB%E3%83%BB%E9%98%AA%E6%80%A5%E8%8A%9D%E7%94%B0%E7%94%BA%E3%83%93%E3%83%AB%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) ↔ 梅田の地下街・駅：市の接続ビル一覧（55棟）にもホワイティの接続施設（19）にも載っていない。「つながっていない」と書いた資料はない（`osaka-city-taisaku`）

### C　接不到地下通道網的區塊（1 個；其中完全沒有連接器 0 個）

判斷法：頁面自己的找路程式（`tools/zone_reach.js`，推測的連接和建物外框推出的落點也算）從地下通道固定起點 `midosuji-umeda-south` 排不到路線。

- [阪神百貨店東側の通路](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E7%99%BE%E8%B2%A8%E5%BA%97%E6%9D%B1%E5%81%B4%E3%81%AE%E9%80%9A%E8%B7%AF%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0) B1（`hanshin-east-passage-b1`）：連接器都已畫在地下通道網裡（`in_osm`），但這個區塊沒有通道節點，頁面不能把它當目的地；`c03` 通道（未核對）、`c04` 坡道（未核對）

### D　沒有路線的店（建物樓層，共 323 間）

算法：頁面排不到該建物樓層（手寫的區塊，或頁面替沒有區塊的樓層產生的 `bld:` 區塊；同 C 的判斷法），且該店不在地下通道網的店單裡。頁面寫的 94 個地點用的是頁面自己的算法，這裡沒有重現。

- 梅田楽天地ビル B1：1 間
- 梅田楽天地ビル 1F：7 間
- 梅田楽天地ビル 2F：1 間
- ハービスENT 1F：4 間
- ハービスENT 3F：1 間
- ハービスENT 4F：1 間
- ACTⅢ 1F：3 間
- ACTⅢ 2F：3 間
- 堂島アーバンライフ B1：2 間
- 堂島アーバンライフ 1F：4 間
- ギャザ阪急 B1：1 間
- ギャザ阪急 1F：1 間
- ギャザ阪急 2F：1 間
- ギャザ阪急 3F：1 間
- ギャザ阪急 5F：1 間
- ギャザ阪急 6F：1 間
- NU茶屋町 B1：1 間
- NU茶屋町 1F：1 間
- NU茶屋町 2F：1 間
- NU茶屋町 6F：2 間
- EXCEL UMEDA 1F：1 間
- EXCEL UMEDA 3F：2 間
- EXCEL UMEDA 4F：1 間
- EXCEL UMEDA 5F：1 間
- 阪急グランドビル 1F：3 間
- 阪急グランドビル 2F：2 間
- GUILDビル 3F：1 間
- GUILDビル 5F：1 間
- GUILDビル 7F：1 間
- GUILDビル 8F：1 間
- GUILDビル 10F：1 間
- 阪急芝田町ビル 5F：2 間
- 阪急芝田町ビル 8F：1 間
- 阪急芝田町ビル 9F：1 間
- 阪急芝田町ビル 10F：1 間
- 幸田 ビル B1：2 間
- 幸田 ビル 1F：1 間
- 幸田 ビル 3F：1 間
- OSビル 1F：2 間
- OSビル 8F：1 間
- 北大阪角田町ビル 1F：2 間
- 北大阪角田町ビル 2F：1 間
- 北大阪角田町ビル 3F：1 間
- EST 1F：3 間
- EST 2F：1 間
- 桜橋千代田ビル 1F：4 間
- 阪急かっぱ横丁 1F：3 間
- 阪急かっぱ横丁 2F：1 間
- 堂島アバンザ 1F：1 間
- 北館 2F：4 間
- 富士ビル 1F：3 間
- 永楽ビル 1F：2 間
- 永楽ビル 3F：1 間
- 北シャトービル 1F：1 間
- 北シャトービル 5F：1 間
- 北シャトービル 6F：1 間
- メイプルビル芝田 B1：1 間
- メイプルビル芝田 1F：1 間
- メイプルビル芝田 5F：1 間
- 水野ビル（茶屋町） 1F：3 間
- 高橋ビルディング 1F：1 間
- 高橋ビルディング 5F：1 間
- 高橋ビルディング 7F：1 間
- SWING うめだ 1F：1 間
- SWING うめだ 5F：1 間
- SWING うめだ 8F：1 間
- 扇会館 1F：2 間
- 扇会館 3F：1 間
- クニタビル 1F：1 間
- クニタビル 2F：1 間
- 堂島 メリー センター B1：1 間
- 堂島 メリー センター 1F：1 間
- 堂島 メリー センター 3F：1 間
- 吉紹ビル 3F：1 間
- 吉紹ビル 4F：1 間
- 吉紹ビル 5F：1 間
- 梅仙堂ビル 1F：3 間
- 北阪急ビル 1F：2 間
- 北阪急ビル 2F：1 間
- 阪神産經桜橋ビル 1F：3 間
- 曽根崎センタービル 1F：1 間
- OIT梅田タワー 1F：1 間
- OIT梅田タワー 2F：1 間
- OIT梅田タワー 21F：1 間
- ガーデン6 B1：3 間
- 加納ビル 1F：1 間
- 加納ビル 2F：1 間
- 加納ビル 3F：1 間
- K'sスクエアビル 1F：3 間
- 小蝶ビル 1F：1 間
- 小蝶ビル 2F：1 間
- 小蝶ビル 3F：1 間
- イースクエア茶屋町 4F：2 間
- イースクエア茶屋町 6F：1 間
- 梅新 ポン ・ ヌーボー ビル B1：1 間
- 梅新 ポン ・ ヌーボー ビル 2F：1 間
- 梅新 ポン ・ ヌーボー ビル 3F：1 間
- ジャスミン曽根崎ビル 4F：2 間
- ジャスミン曽根崎ビル 9F：1 間
- 松本ビル 5F：1 間
- 松本ビル 8F：1 間
- 松本ビル 9F：1 間
- 第2柴田ビル 1F：3 間
- 梅田スカイビル B1：1 間
- 梅田スカイビル 1F：1 間
- 桜橋御幸ビル 1F：2 間
- 日本生命梅田ビル 1F：2 間
- 近鉄堂島ビル 1F：2 間
- 浪速ビル 1F：2 間
- お初天神ビル B1：1 間
- お初天神ビル 1F：1 間
- ABC-MART梅田ビル 1F：1 間
- 桜橋第一ビル 1F：2 間
- MF桜橋ビル 1F：2 間
- 澤田東急ビル 1F：2 間
- ガーデン5 B1：2 間
- クリエ 堂島 1F：2 間
- 和光ビル B1：2 間
- 老松ビル 1F：1 間
- 老松ビル 2F：1 間
- 堂島プラザビル 1F：1 間
- マルイト西梅田ビル 8F：2 間
- 堂島永和ビルディング 1F：2 間
- 酒井ビル 1F：1 間
- 酒井ビル 5F：1 間
- プラザ梅田ビル 1F：2 間
- 第二渋観ビル 1F：1 間
- 第二渋観ビル 2F：1 間
- 第3シンコービル 1F：1 間
- 第3シンコービル 3F：1 間
- 梅田滋賀ビル 1F：1 間
- 梅田滋賀ビル 2F：1 間
- ミスターりんビル 1F：1 間
- USビル 1F：1 間
- USビル 2F：1 間
- 堂島 地田ビル・Ⅲ 1F：1 間
- 堂島 地田ビル・Ⅲ 2F：1 間
- 花柳 ビル 1F：2 間
- アトレ御堂筋 1F：1 間
- アトレ御堂筋 2F：1 間
- 琴屋ビル 2F：1 間
- 琴屋ビル 4F：1 間
- 備後屋ビル B1：1 間
- 備後屋ビル 1F：1 間
- ヒルトンプラザ ウエスト 1F：2 間
- 南館 パークタワー パークタワー 1F：1 間
- 南館 パークタワー パークタワー 3F：1 間
- 桜橋南ビル 4F：1 間
- 桜橋南ビル 5F：1 間
- 新堂島ビル 2F：1 間
- 日食物産ビル 1F：1 間
- Nippo北新地ビル 1F：2 間
- 大橋 ビル 1F：2 間
- 国道 ビル 1F：2 間
- 堂島 センター ビル 1F：2 間
- 桜橋ホワイトビル 1F：1 間
- 桜橋ホワイトビル 5F：1 間
- NAKAJIMA B.L.D 2F：1 間
- NAKAJIMA B.L.D 6F：1 間
- 梅新 スクエア 1F：1 間
- ニュー大東洋ビル 2F：1 間
- 日本生命梅田第二ビル 1F：1 間
- 阪急 産業 梅田 ビル 1F：1 間
- 日生ビル 東館 1F：1 間
- 梅電ビル 1F：1 間
- 開成茶屋町ビルディング 1F：1 間
- 梅田 清和 ビル 1F：1 間
- 若杉大阪駅前ビル 1F：1 間
- 桜橋西ビル 1F：1 間
- 大信東梅田ビル 1F：1 間
- 伊勢屋ビル 1F：1 間
- 桜橋深川ビル 1F：1 間
- 大西茶屋町ビル 1F：1 間
- 田園ビル 2F：1 間
- ビールディング北新地 1F：1 間
- 北新地鍵屋ビル 1F：1 間
- 新日本新地ビル東館 2F：1 間
- 大西ビル 1F：1 間
- 桜橋プラザビル 1F：1 間
- 第3青山ビル B1：1 間
- 宇治電ビル 1F：1 間
- 寿 ビル 1F：1 間
- 楽ビル 1F：1 間
- Pearl Plaza 1F：1 間
- 串かつだるま 4F：1 間
- サプライズビル 1F：1 間
- 神産堂島ビル 1F：1 間
- AD ビル 梅田 1F：1 間
- 安楽ビル 1F：1 間
- 東洋ビル 新館 B1：1 間
- 第2大川ビル 1F：1 間
- 昭和ビル 1F：1 間
- Access Building 1F：1 間
- ステージお初天神表参道ビル 1F：1 間
- NS bldg 1F：1 間
- 堂北山二ビル 1F：1 間
- ホテルモントレ ル・フレール大阪 1F：1 間
- エスパシオン梅田ビル 1F：1 間
- 東阪急ビル B1：1 間
- Sidetrip 11 1F：1 間
- 三共梅田ビル 3F：1 間
- 松田ビル 1F：1 間
- 梅田センタービル B1：1 間
- シログチビル B1：1 間
- 名古屋銀行 大阪ビル 1F：1 間
- 新山本ビル 1F：1 間
- 日進ビル 1F：1 間
- ラッキービル 2F：1 間
- CIビル 2F：1 間
- アパホテル&リゾート 大阪梅田駅タワー 5F：1 間
- 平田第二レジャービル 1F：1 間
- はつ根ビル 2F：1 間
- GOTS 5 1F：1 間
- モギビル 1F：1 間
- レイソル曽根崎 B1：1 間
- エンジェルビル 2F：1 間
- 曽根崎ムーンビル 1F：1 間
- ニュー ミュンヘン 1F：1 間
- 梅田パルビル 4F：1 間
- HEP NAVIO 1F：1 間
- ナベルホンジョウ 1F：1 間
- 蛸之徹 1F：1 間
- D.D. HOUSE 2F：1 間
- ゼネラルビル 1F：1 間
- アバンタント 堂島 1F：1 間
- 南館 ゲートタワー 1F：1 間
- 京阪堂島ビル 1F：1 間
- 鈴木ビル 2F：1 間
- 虎寿司 2F：1 間
- フレンドビル 5F：1 間
- 長瀧ビル 1F：1 間
- 三宅製氷営業所 1F：1 間
- 正龍アセット北新地ビル 1F：1 間
- Four Season 7 2F：1 間
- 京富ビル 1F：1 間
- エム・タナカ梅田ビル 1F：1 間
- 梅田東ビル（旧第八新興ビル） 1F：1 間
- 山本 ビル 1F：1 間
- 西阪急ビル 1F：1 間
- 梅田パシフィックビルディング 1F：1 間
- 日宝堂島センター 1F：1 間
- 堂島リンデンビル 1F：1 間
- 第三サウスビル 1F：1 間
- 堂島 上 ビル 1F：1 間
- ブリーゼタワー 1F：1 間
- 水野ビル（OSM way 181068614） 2F：1 間
- 上島ビル 1F：1 間
- ポネール ビル 1F：1 間
- 梅田アスカビル 1F：1 間

### E　資料裡幾乎沒有的梅田設施（13 項）

名單是常見設施，只拿來對我們自己的檔案，沒有查過 Google。

- [阪急三番街](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E4%B8%89%E7%95%AA%E8%A1%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（地下商場）：只出現在連接資料（沒有收錄店家和樓層）
- [阪急うめだ本店](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%81%86%E3%82%81%E3%81%A0%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（百貨店）：只出現在連接資料（沒有收錄店家和樓層）
- [阪神梅田本店](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E7%A5%9E%E6%A2%85%E7%94%B0%E6%9C%AC%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（百貨店）：只出現在連接資料（沒有收錄店家和樓層）
- [大丸梅田店](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E4%B8%B8%E6%A2%85%E7%94%B0%E5%BA%97%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（百貨店）：只出現在連接資料（沒有收錄店家和樓層）
- [ルクア大阪](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%82%AF%E3%82%A2%E5%A4%A7%E9%98%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：不在資料裡
- [ルクア イーレ](https://www.google.com/maps/search/?api=1&query=%E3%83%AB%E3%82%AF%E3%82%A2%20%E3%82%A4%E3%83%BC%E3%83%AC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：只出現在連接資料（沒有收錄店家和樓層）
- [ヒルトンプラザウエスト](https://www.google.com/maps/search/?api=1&query=%E3%83%92%E3%83%AB%E3%83%88%E3%83%B3%E3%83%97%E3%83%A9%E3%82%B6%E3%82%A6%E3%82%A8%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：只出現在連接資料（沒有收錄店家和樓層）
- [ヒルトンプラザイースト](https://www.google.com/maps/search/?api=1&query=%E3%83%92%E3%83%AB%E3%83%88%E3%83%B3%E3%83%97%E3%83%A9%E3%82%B6%E3%82%A4%E3%83%BC%E3%82%B9%E3%83%88%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：不在資料裡
- [ドージマ地下センター（ドーチカ）](https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%BC%E3%82%B8%E3%83%9E%E5%9C%B0%E4%B8%8B%E3%82%BB%E3%83%B3%E3%82%BF%E3%83%BC%EF%BC%88%E3%83%89%E3%83%BC%E3%83%81%E3%82%AB%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（地下街）：不在資料裡
- [阪急ブリーゼ](https://www.google.com/maps/search/?api=1&query=%E9%98%AA%E6%80%A5%E3%83%96%E3%83%AA%E3%83%BC%E3%82%BC%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（大樓）：不在資料裡
- [HEPナビオ](https://www.google.com/maps/search/?api=1&query=HEP%E3%83%8A%E3%83%93%E3%82%AA%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：只出現在連接資料（沒有收錄店家和樓層）
- [大阪ステーションシティ](https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%98%AA%E3%82%B9%E3%83%86%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%B7%E3%83%86%E3%82%A3%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（購物中心）：不在資料裡
- [ガーデンアベニュー（西梅田地下歩行者道路）](https://www.google.com/maps/search/?api=1&query=%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%E3%82%A2%E3%83%99%E3%83%8B%E3%83%A5%E3%83%BC%EF%BC%88%E8%A5%BF%E6%A2%85%E7%94%B0%E5%9C%B0%E4%B8%8B%E6%AD%A9%E8%A1%8C%E8%80%85%E9%81%93%E8%B7%AF%EF%BC%89%20%E5%A4%A7%E9%98%AA%20%E6%A2%85%E7%94%B0)（地下通道）：只出現在連接資料（沒有收錄店家和樓層）
