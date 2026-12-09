/* 雅思學術組練習題庫（原創仿真題）
   雅思官方不公開考過的題目，劍橋真題書有版權，所以這裡的題目都是照雅思題型自己出的：
   寫作 Task 1（圖表）、Task 2（議論文）、口說 Part 1–3、閱讀（三篇文章，附答案與解析）。
   聽力需要錄音，請用「官方免費練習」裡的連結。
   要加題目直接照格式往下加，id 不要改（作答紀錄靠 id 認）。 */
window.IELTS = {

/* ---------- 寫作 Task 1：chart.kind = line | bar | pie | table | process ---------- */
t1: [
  { id: "t1-01", title: "三個國家的網路使用率（2000–2020）", kind: "line",
    prompt: "The graph below shows the percentage of the population with access to the internet in three countries between 2000 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { unit: "%", x: ["2000", "2005", "2010", "2015", "2020"], max: 100,
      series: [{ name: "Country A", v: [42, 63, 78, 87, 93] }, { name: "Country B", v: [8, 21, 45, 66, 81] }, { name: "Country C", v: [2, 5, 12, 30, 58] }] },
    hint: "總覽：三國都上升，A 一直最高，C 起點最低但後十年成長最快。分兩段：A 和 B 的趨勢／C 的追趕；寫出起點、終點和交叉點附近的數字。" },
  { id: "t1-02", title: "某城市各交通方式的通勤人數（1990 vs 2020）", kind: "bar",
    prompt: "The chart below shows the number of commuters (in thousands) using different methods of transport to travel to work in a city in 1990 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { unit: "千人", x: ["Car", "Bus", "Train", "Bicycle", "Walking"], max: 300,
      series: [{ name: "1990", v: [240, 120, 60, 35, 50] }, { name: "2020", v: [180, 95, 150, 80, 45] }] },
    hint: "總覽：開車仍最多但下降，火車和腳踏車大幅成長。分組：減少的（car、bus、walking）／增加的（train 變 2.5 倍、bicycle 超過兩倍）。" },
  { id: "t1-03", title: "家庭支出比例（1980 vs 2020）", kind: "pie",
    prompt: "The pie charts below show how the average household in one country spent its income in 1980 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { pies: [
      { name: "1980", v: [["Food", 34], ["Housing", 22], ["Transport", 12], ["Clothing", 11], ["Leisure", 8], ["Other", 13]] },
      { name: "2020", v: [["Food", 18], ["Housing", 33], ["Transport", 15], ["Clothing", 5], ["Leisure", 16], ["Other", 13]] }] },
    hint: "總覽：最大宗從食物變成住房；食物和衣服比例下降，住房、休閒上升。Other 不變可以一句帶過。" },
  { id: "t1-04", title: "五所大學的國際學生（表格）", kind: "table",
    prompt: "The table below gives information about international students at five universities in 2010 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { head: ["University", "Int'l students 2010", "Int'l students 2020", "% of all students 2020"],
      rows: [["North", "2,400", "5,100", "28%"], ["Central", "3,800", "4,200", "19%"], ["Coastal", "1,100", "3,900", "31%"], ["Valley", "900", "850", "6%"], ["Metro", "5,600", "7,300", "24%"]] },
    hint: "總覽：除了 Valley 都增加；Metro 人數最多，但 Coastal 比例最高、成長最快（約 3.5 倍）。表格題不要每格都寫，挑最大、最小、變化最多的。" },
  { id: "t1-05", title: "回收玻璃瓶的流程", kind: "process",
    prompt: "The diagram below shows the process of recycling glass bottles.\n\nSummarise the information by selecting and reporting the main features.",
    chart: { steps: ["Bottles collected from recycling bins", "Transported to a sorting plant", "Sorted by colour (clear / green / brown)", "Washed to remove labels and dirt", "Crushed into small pieces (cullet)", "Melted in a furnace at 1,500°C", "Moulded into new bottles", "Filled and delivered to shops"] },
    hint: "總覽：共 8 個步驟，從收集到重新上架，是一個循環。多用被動語態（are collected, are sorted）和順序詞（first, once, after that, finally）。" },
  { id: "t1-06", title: "全球三種能源的發電量（1990–2030 預測）", kind: "line",
    prompt: "The graph below shows electricity generation from three sources worldwide from 1990 to 2020, with projections to 2030.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { unit: "TWh（千）", x: ["1990", "2000", "2010", "2020", "2030*"], max: 12,
      series: [{ name: "Coal", v: [4.4, 6.0, 8.7, 9.4, 8.0] }, { name: "Natural gas", v: [1.7, 2.7, 4.8, 6.3, 6.8] }, { name: "Solar & wind", v: [0.0, 0.1, 0.4, 2.4, 7.5] }] },
    hint: "總覽：煤一直最多但預計下降；太陽能和風能從幾乎零暴增，2030 年預計接近煤。預測要用 is expected / is projected to。" },
  { id: "t1-07", title: "各年齡層每週運動時數（男 vs 女）", kind: "bar",
    prompt: "The chart below shows the average number of hours per week spent on sport and exercise by men and women in different age groups in one country.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { unit: "小時／週", x: ["16–24", "25–34", "35–44", "45–54", "55–64", "65+"], max: 6,
      series: [{ name: "Men", v: [5.2, 4.1, 3.0, 2.6, 2.8, 3.1] }, { name: "Women", v: [3.8, 3.2, 2.5, 2.4, 2.9, 2.7] }] },
    hint: "總覽：年輕人最多、中年最少、退休後略回升；多數年齡層男生多於女生，只有 55–64 歲女生略高。" },
  { id: "t1-08", title: "博物館參觀人數（表格，按月份）", kind: "table",
    prompt: "The table below shows the number of visitors to three museums in one city in four different months of 2023.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    chart: { head: ["Museum", "January", "April", "July", "October"],
      rows: [["Science Museum", "42,000", "55,000", "96,000", "48,000"], ["Art Gallery", "31,000", "38,000", "41,000", "36,000"], ["History Museum", "18,000", "27,000", "35,000", "22,000"]] },
    hint: "總覽：三間都在 7 月最多、1 月最少；科學博物館每個月都最多，而且季節變化最大（7 月是 1 月的兩倍多），美術館最穩定。" },
],

/* ---------- 寫作 Task 2：type = 同意與否 / 雙方觀點 / 優缺點 / 原因與解決 / 兩問題 ---------- */
t2: [
  // 教育
  { id: "t2-01", topic: "教育", type: "同意與否", q: "Some people believe that university education should be free for all students, regardless of their financial background. To what extent do you agree or disagree?", hint: "立場可以部分同意：公平與人才（支持）vs 稅負與學位貶值（保留）；提出折衷，例如依收入補助。" },
  { id: "t2-02", topic: "教育", type: "雙方觀點", q: "Some people think that schools should focus on academic subjects such as mathematics and science, while others believe that practical skills like cooking and managing money are equally important. Discuss both views and give your own opinion.", hint: "一段學科（升學、邏輯訓練），一段生活技能（獨立、理財），結論說兩者可以融合（例如數學課教預算）。" },
  { id: "t2-03", topic: "教育", type: "優缺點", q: "More and more students are choosing to take online courses instead of attending classes in person. Do the advantages of this trend outweigh the disadvantages?", hint: "優點：彈性、費用、資源；缺點：自律、社交、實作課。要明確回答 outweigh 與否。" },
  // 科技
  { id: "t2-04", topic: "科技", type: "同意與否", q: "Artificial intelligence will soon replace teachers in the classroom. To what extent do you agree or disagree?", hint: "多半不同意：AI 適合個人化練習與批改，但老師負責動機、品格、情緒支持；AI 是輔助。" },
  { id: "t2-05", topic: "科技", type: "原因與解決", q: "Many young people today spend several hours a day on social media. What problems does this cause, and what can be done to solve them?", hint: "問題：專注力、睡眠、比較心理與焦慮；解法：平台設計（時間提醒）、學校數位素養課、家長示範。" },
  { id: "t2-06", topic: "科技", type: "兩問題", q: "Nowadays, many people work from home using technology. Why is this happening? Is it a positive or negative development?", hint: "兩個問題都要答：原因（網路、疫情後習慣、公司省成本）＋評價（整體正面但要注意孤立與工作生活界線）。" },
  // 環境
  { id: "t2-07", topic: "環境", type: "同意與否", q: "Governments should make it illegal for companies to use single-use plastic packaging. To what extent do you agree or disagree?", hint: "同意但要有過渡期：海洋汙染、自願措施成效有限；顧慮是成本與替代材料，可用分階段禁令和補助。" },
  { id: "t2-08", topic: "環境", type: "雙方觀點", q: "Some people think that individuals can do little to improve the environment and only governments and large companies can make a difference. Others believe individuals have an important role. Discuss both views and give your own opinion.", hint: "政府企業：規模、法規；個人：消費選擇推動市場、投票。結論：兩者互相推動。" },
  { id: "t2-09", topic: "環境", type: "原因與解決", q: "In many cities, air pollution has become a serious problem. What are the causes, and what measures could be taken to reduce it?", hint: "原因：汽機車、工廠、燃煤發電；對策：大眾運輸與電動車、排放標準、再生能源。每個原因配一個對策最清楚。" },
  // 工作
  { id: "t2-10", topic: "工作", type: "雙方觀點", q: "Some people prefer to stay in the same job for their whole career, while others think it is better to change jobs frequently. Discuss both views and give your own opinion.", hint: "穩定：資歷、深度、福利；常換：技能多元、薪資成長、人脈。個人看法可依產業與人生階段而定。" },
  { id: "t2-11", topic: "工作", type: "同意與否", q: "A four-day working week would benefit both employees and employers. To what extent do you agree or disagree?", hint: "員工：休息、家庭；雇主：生產力、留才。保留：服務業輪班、客戶期待。" },
  { id: "t2-12", topic: "工作", type: "優缺點", q: "In some countries, many young people are choosing to work for themselves rather than for a company. What are the advantages and disadvantages of this?", hint: "優點：自主、創新、收入上限高；缺點：收入不穩、沒有保險退休金、工時長。" },
  // 健康
  { id: "t2-13", topic: "健康", type: "原因與解決", q: "Obesity rates among children are increasing in many countries. What are the causes of this problem, and what can be done about it?", hint: "原因：加工食品、螢幕時間、運動少；解法：校園餐飲規範、體育課時數、含糖飲料稅。" },
  { id: "t2-14", topic: "健康", type: "同意與否", q: "Governments should spend more money on preventing illness than on treating people who are already sick. To what extent do you agree or disagree?", hint: "預防長期省錢（疫苗、篩檢、健康教育），但不能犧牲治療；建議提高預防比例而非取代。" },
  { id: "t2-15", topic: "健康", type: "雙方觀點", q: "Some people believe that the government should be responsible for people's health, while others think that individuals should take care of their own health. Discuss both views and give your own opinion.", hint: "政府：公衛、健保、法規；個人：生活習慣。結論：政府創造環境，個人做選擇。" },
  // 都市與住房
  { id: "t2-16", topic: "城市", type: "優缺點", q: "More and more people are moving from the countryside to live in cities. Do the advantages of this outweigh the disadvantages?", hint: "優點：工作、教育、醫療；缺點：房價、壅塞、鄉村空洞化。表明立場。" },
  { id: "t2-17", topic: "城市", type: "原因與解決", q: "Housing in many large cities has become too expensive for young people. What are the reasons for this, and how can the problem be solved?", hint: "原因：人口集中、投資炒房、供給不足；解法：社會住宅、空屋稅、發展衛星城市與交通。" },
  { id: "t2-18", topic: "城市", type: "同意與否", q: "Cities should ban private cars from their centres. To what extent do you agree or disagree?", hint: "支持：空氣、安全、步行經濟；反對：身障者、送貨、商家。可提折衷：收費區、特定時段。" },
  // 社會與家庭
  { id: "t2-19", topic: "社會", type: "兩問題", q: "In many countries, people are getting married and having children later in life. What are the reasons for this? Is this a positive or negative development?", hint: "原因：教育延長、經濟壓力、觀念改變；評價：個人層面正面（準備好），社會層面有少子化問題。" },
  { id: "t2-20", topic: "社會", type: "雙方觀點", q: "Some people think that older people should be cared for by their families, while others believe that the government should provide care homes. Discuss both views and give your own opinion.", hint: "家庭：情感、文化；政府：專業照護、雙薪家庭沒時間。結論：社區照護＋家庭參與。" },
  { id: "t2-21", topic: "社會", type: "同意與否", q: "It is more important for children to learn how to cooperate than to compete. To what extent do you agree or disagree?", hint: "合作：團隊工作、社會；競爭：動機、韌性。可主張合作優先，但健康的競爭也有價值。" },
  // 文化與旅遊
  { id: "t2-22", topic: "文化", type: "優缺點", q: "International tourism has grown rapidly in recent decades. Do the advantages of this for local communities outweigh the disadvantages?", hint: "優點：就業、文化交流、保存古蹟的經費；缺點：過度觀光、物價、環境破壞。" },
  { id: "t2-23", topic: "文化", type: "同意與否", q: "Museums and art galleries should be free for everyone to visit. To what extent do you agree or disagree?", hint: "支持：教育、公平；反對：維護經費。可提：本地居民免費、觀光客收費或自由捐款。" },
  { id: "t2-24", topic: "文化", type: "兩問題", q: "Many traditional languages are disappearing. Why is this happening, and does it matter?", hint: "原因：全球化、英語與官方語言的經濟優勢、年輕人遷移；重要性：語言承載文化知識與身分認同。" },
  // 政府與經濟
  { id: "t2-25", topic: "政府", type: "雙方觀點", q: "Some people think that governments should spend money on space exploration, while others believe the money should be spent on solving problems on Earth. Discuss both views and give your own opinion.", hint: "太空：科技外溢（衛星、材料）、長遠；地球：貧窮、氣候。結論：比例小、成果回饋地球。" },
  { id: "t2-26", topic: "政府", type: "同意與否", q: "Governments should raise taxes on unhealthy foods such as fast food and sugary drinks. To what extent do you agree or disagree?", hint: "同意：價格影響行為、稅收可做公衛；反對：對低收入者負擔重、干預自由。可提把稅收補貼蔬果。" },
  { id: "t2-27", topic: "政府", type: "優缺點", q: "In some countries, the government pays for all public transport, making it free for everyone. What are the advantages and disadvantages of this policy?", hint: "優點：減少開車與汙染、公平；缺點：財政負擔、擁擠、服務品質下降。" },
  // 媒體
  { id: "t2-28", topic: "媒體", type: "原因與解決", q: "False information spreads quickly on the internet. What problems does this cause, and what can be done to address them?", hint: "問題：公共衛生、選舉、社會對立；解法：平台查核與標註、媒體素養教育、法規對惡意散布者。" },
  { id: "t2-29", topic: "媒體", type: "同意與否", q: "Advertising aimed at children should be banned. To what extent do you agree or disagree?", hint: "支持：兒童判斷力不足、垃圾食物；反對：難以界定、影響兒童節目經費。可限制特定產品或時段。" },
  { id: "t2-30", topic: "媒體", type: "雙方觀點", q: "Some people think that newspapers and television news should focus on good news, while others believe it is more important to report problems. Discuss both views and give your own opinion.", hint: "好消息：心理健康、希望；壞消息：監督權力、提醒風險。結論：報導問題同時呈現解法（solutions journalism）。" },
  // 運動與休閒
  { id: "t2-31", topic: "休閒", type: "同意與否", q: "Professional athletes are paid far too much money compared with people in other jobs such as nurses or teachers. To what extent do you agree or disagree?", hint: "支持：社會價值不對等；反對：市場、職業生涯短、帶來收入。可討論市場價格 vs 社會價值。" },
  { id: "t2-32", topic: "休閒", type: "兩問題", q: "Fewer people are reading books for pleasure than in the past. Why is this the case? What can be done to encourage more people to read?", hint: "原因：短影音、時間零碎、娛樂選擇多；鼓勵：圖書館活動、有聲書與電子書、學校自由閱讀時間。" },
  // 科學與動物
  { id: "t2-33", topic: "科學", type: "同意與否", q: "Using animals for testing medicines is necessary for the development of new treatments. To what extent do you agree or disagree?", hint: "必要性：安全性、法規；反對：倫理、替代方法（細胞模型、電腦模擬）。可主張逐步減少（3R 原則）。" },
  { id: "t2-34", topic: "科學", type: "雙方觀點", q: "Some people believe that zoos are cruel and should be closed, while others think they play an important role in protecting wildlife. Discuss both views and give your own opinion.", hint: "反對：空間、行為異常；支持：保育繁殖、研究、教育。結論：改革成保育中心而非關閉。" },
  // 全球化
  { id: "t2-35", topic: "全球化", type: "優缺點", q: "Large international companies are opening branches in many countries around the world. Do the advantages of this outweigh the disadvantages?", hint: "優點：就業、技術轉移、商品便宜；缺點：擠壓本土小店、文化同質化、利潤外流。" },
  { id: "t2-36", topic: "全球化", type: "同意與否", q: "Learning a foreign language is a waste of time now that translation software is so advanced. To what extent do you agree or disagree?", hint: "不同意：翻譯軟體無法處理語氣、文化與即時互動；學語言還訓練思考與理解他人。" },
],

/* ---------- 口說 ---------- */
p1: [
  { topic: "Work or studies", qs: ["Do you work or are you a student?", "What do you like most about your job/studies?", "Is there anything you would like to change about it?", "Do you plan to continue in this field in the future?"] },
  { topic: "Hometown", qs: ["Where is your hometown?", "What is it famous for?", "Has it changed much since you were a child?", "Would you like to live there in the future?"] },
  { topic: "Morning routine", qs: ["What do you usually do in the morning?", "Do you prefer getting up early or late?", "Is breakfast important to you?", "Has your morning routine changed recently?"] },
  { topic: "Reading", qs: ["Do you like reading?", "What kinds of books do you read?", "Do you prefer paper books or e-books?", "Did you read a lot when you were a child?"] },
  { topic: "Weather", qs: ["What's the weather like where you live?", "What's your favourite kind of weather?", "Does the weather affect your mood?", "Do you check the weather forecast often?"] },
  { topic: "Mobile phones", qs: ["How often do you use your phone?", "What do you mostly use it for?", "Could you live without your phone for a day?", "Do you think people use their phones too much?"] },
  { topic: "Shopping", qs: ["Do you enjoy shopping?", "Do you prefer shopping online or in stores?", "What was the last thing you bought?", "Do you ever buy things you don't need?"] },
  { topic: "Music", qs: ["What kind of music do you like?", "When do you usually listen to music?", "Have you ever learned to play an instrument?", "Is music important in your culture?"] },
  { topic: "Public transport", qs: ["How do you usually get around?", "Is public transport good where you live?", "Do you prefer buses or trains?", "How could public transport be improved?"] },
  { topic: "Friends", qs: ["Do you have many friends?", "How often do you meet your friends?", "What do you usually do together?", "Is it easy to make new friends as an adult?"] },
  { topic: "Food and cooking", qs: ["Do you like cooking?", "What's your favourite dish?", "Do you prefer eating at home or eating out?", "Is there any food you didn't like as a child but like now?"] },
  { topic: "Plants and nature", qs: ["Do you have any plants at home?", "Do you like spending time in nature?", "Are there many parks near where you live?", "Did you learn about plants at school?"] },
],
p2: [
  { id: "p2-01", title: "Describe a skill that took you a long time to learn.", bullets: ["what the skill is", "when and how you learned it", "why it took a long time", "and explain how you feel about this skill now."],
    p3: ["What skills do young people need to learn today?", "Is it better to learn a skill from a teacher or by yourself online?", "Why do some people give up learning new skills?", "Will the skills people need change in the future because of technology?"] },
  { id: "p2-02", title: "Describe a place you visited that was very crowded.", bullets: ["where it was", "when you went there", "why it was crowded", "and explain how you felt about being there."],
    p3: ["Why do people like to go to crowded places?", "How can cities reduce crowding in tourist areas?", "Do you think cities will become more crowded in the future?", "What are the effects of overcrowding on people's health?"] },
  { id: "p2-03", title: "Describe a person who has inspired you.", bullets: ["who this person is", "how you know about them", "what they have done", "and explain why they inspired you."],
    p3: ["What qualities make someone a good role model?", "Do celebrities have a responsibility to set a good example?", "Who influences children more: parents or teachers?", "Has social media changed who young people look up to?"] },
  { id: "p2-04", title: "Describe a time when you helped someone.", bullets: ["who you helped", "what the situation was", "how you helped them", "and explain how you felt afterwards."],
    p3: ["Why do some people enjoy helping others?", "Should schools teach children to volunteer?", "Are people less willing to help strangers than in the past?", "Should the government or charities help people in need?"] },
  { id: "p2-05", title: "Describe a piece of technology you find useful.", bullets: ["what it is", "when you got it", "how you use it", "and explain why it is useful to you."],
    p3: ["How has technology changed the way people communicate?", "Do older people find it difficult to use new technology?", "Are there any disadvantages to relying on technology?", "What technology do you think will be important in the future?"] },
  { id: "p2-06", title: "Describe a book or film that made a strong impression on you.", bullets: ["what it was", "when you read or watched it", "what it was about", "and explain why it made a strong impression on you."],
    p3: ["Why do some people prefer films to books?", "Should films based on books stay close to the original story?", "What can people learn from stories?", "How has the way people watch films changed?"] },
  { id: "p2-07", title: "Describe an important decision you made.", bullets: ["what the decision was", "when you made it", "how you made it", "and explain why it was important."],
    p3: ["What important decisions do young people have to make?", "Should parents make decisions for their children?", "Is it better to make decisions quickly or slowly?", "Why do some people find it hard to make decisions?"] },
  { id: "p2-08", title: "Describe a goal you hope to achieve in the future.", bullets: ["what the goal is", "when you set this goal", "what you are doing to achieve it", "and explain why this goal is important to you."],
    p3: ["Is it important for people to set goals?", "Why do some people fail to achieve their goals?", "Should companies set goals for their employees?", "Do young people today have different goals from their parents' generation?"] },
  { id: "p2-09", title: "Describe a time when you were very busy.", bullets: ["when it was", "what you had to do", "how you managed your time", "and explain how you felt during this time."],
    p3: ["Why are people busier today than in the past?", "How can people manage stress at work?", "Is it good for children to have many after-school activities?", "Should employers limit working hours?"] },
  { id: "p2-10", title: "Describe a park or garden you like to visit.", bullets: ["where it is", "what it looks like", "what people do there", "and explain why you like it."],
    p3: ["Why are parks important in cities?", "Should governments spend more money on public green spaces?", "Do young people and older people use parks differently?", "How can people be encouraged to spend more time outdoors?"] },
  { id: "p2-11", title: "Describe a traditional festival in your country.", bullets: ["what it is", "when it takes place", "what people do during it", "and explain how you feel about this festival."],
    p3: ["Why are traditional festivals important?", "Are festivals becoming too commercial?", "Do young people still care about traditional festivals?", "What can be done to protect traditional culture?"] },
  { id: "p2-12", title: "Describe a time you had to learn something quickly.", bullets: ["what you had to learn", "why you had to learn it quickly", "how you learned it", "and explain whether you were successful."],
    p3: ["What is the best way to learn something quickly?", "Is it better to learn things gradually?", "How has the internet changed the way people learn?", "Do people need to keep learning throughout their lives?"] },
  { id: "p2-13", title: "Describe a website or app you often use.", bullets: ["what it is", "how you found it", "what you use it for", "and explain why you use it often."],
    p3: ["What kinds of apps are popular in your country?", "Should children be allowed to use apps freely?", "How do apps make money if they are free?", "Are people worried about privacy when using apps?"] },
  { id: "p2-14", title: "Describe a journey you remember well.", bullets: ["where you went", "how you travelled", "who you went with", "and explain why you remember it well."],
    p3: ["Why do people enjoy travelling?", "Is it better to travel alone or with others?", "How has air travel affected the environment?", "Will people travel more or less in the future?"] },
  { id: "p2-15", title: "Describe a teacher who had an influence on you.", bullets: ["who the teacher was", "what subject they taught", "what they were like", "and explain how they influenced you."],
    p3: ["What makes a good teacher?", "Is teaching a respected job in your country?", "Should teachers be strict?", "How will the role of teachers change in the future?"] },
  { id: "p2-16", title: "Describe something you bought that you were not satisfied with.", bullets: ["what it was", "when and where you bought it", "why you were not satisfied", "and explain what you did about it."],
    p3: ["Why do people buy things they don't need?", "Is online shopping more risky than shopping in stores?", "Should companies make it easier to return products?", "How does advertising influence what people buy?"] },
],

/* ---------- 閱讀：type = tfng | ynng | mc | gap | match（opts 給選項） ---------- */
rd: [
  { id: "rd-01", title: "The Return of the Urban Beekeeper", min: 20,
    paras: [
      { l: "", t: "In the past two decades, beekeeping has undergone an unexpected revival in the world's major cities. Rooftops in London, Paris and New York now host thousands of hives, and many hotels, office buildings and even museums proudly advertise honey produced on their premises. The trend began partly as a response to widespread reports of honeybee decline, and many urban beekeepers describe their hobby as a small contribution to conservation." },
      { l: "", t: "Cities can, in fact, be surprisingly good places for bees. Urban areas are often warmer than the surrounding countryside, which extends the flowering season of many plants. Parks, private gardens and street trees offer a wide variety of flowers, and city bees are generally less exposed to the agricultural pesticides that are widely blamed for harming rural colonies. Several studies have found that hives in urban areas produce more honey per colony than those on farmland, where vast fields of a single crop provide food for only a few weeks each year." },
      { l: "", t: "However, some ecologists have begun to question whether the boom in urban beekeeping is as beneficial as it appears. The honeybee is just one of more than 20,000 bee species worldwide, and it is not the one most at risk. In Britain alone there are around 270 species of wild bee, many of which are solitary insects that nest in the ground or in hollow stems. Unlike honeybees, which are managed by humans and can be replaced when colonies die, many wild species are in genuine decline. A study in London found that the density of honeybee hives in some central areas had risen so sharply that the available flowers could no longer support them, and researchers warned that honeybees may be competing with wild pollinators for the same limited food." },
      { l: "", t: "There is also concern about disease. Honeybees can carry viruses and parasites which may spread to wild bees when they visit the same flowers. Where hives are densely packed, the risk of such transmission is likely to increase. Some experts therefore argue that the money and enthusiasm currently directed towards installing new hives would do more good if it were used to plant flowers, create nesting habitats and reduce pesticide use in parks." },
      { l: "", t: "Urban beekeeping associations have responded to these criticisms in different ways. A number now encourage members to think carefully before adding hives in areas that are already crowded, and some offer advice on planting bee-friendly gardens alongside their beekeeping courses. Supporters of the hobby also point out that beekeeping has an educational value that is difficult to measure: people who keep bees often become more aware of the importance of pollinators in general and more likely to support wider conservation efforts. The challenge for cities, it seems, is not to choose between honeybees and wild bees, but to ensure that there are enough flowers for both." },
    ],
    groups: [
      { type: "tfng", ins: "Questions 1–6　Do the following statements agree with the information given in the passage? Write TRUE, FALSE or NOT GIVEN.", qs: [
        { n: 1, q: "Some museums in large cities keep beehives on their buildings.", a: "TRUE", ex: "第 1 段：many hotels, office buildings and even museums proudly advertise honey produced on their premises。" },
        { n: 2, q: "The flowering season in cities tends to be shorter than in the countryside.", a: "FALSE", ex: "第 2 段：城市比較暖 which extends the flowering season——是延長，不是縮短。" },
        { n: 3, q: "Urban hives have been found to produce more honey than hives on farmland.", a: "TRUE", ex: "第 2 段：hives in urban areas produce more honey per colony than those on farmland。" },
        { n: 4, q: "The honeybee is the bee species facing the greatest threat of extinction.", a: "FALSE", ex: "第 3 段：it is not the one most at risk。" },
        { n: 5, q: "All of the wild bee species in Britain live in colonies.", a: "FALSE", ex: "第 3 段：many of which are solitary insects——很多是獨居的，所以不是全部都群居。" },
        { n: 6, q: "The number of beekeepers in London has fallen since the study was published.", a: "NOT GIVEN", ex: "文中只說研究發現蜂箱密度太高，沒有提到研究發表後養蜂人數的變化。" },
      ] },
      { type: "gap", ins: "Questions 7–10　Complete the sentences below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", qs: [
        { n: 7, q: "Rural bee colonies are thought to be harmed by agricultural ______.", a: ["pesticides"], ex: "第 2 段：the agricultural pesticides that are widely blamed for harming rural colonies。" },
        { n: 8, q: "On farmland, large fields of one ______ only provide food for bees for a short period.", a: ["crop", "single crop"], ex: "第 2 段：vast fields of a single crop provide food for only a few weeks。" },
        { n: 9, q: "Honeybees may pass on viruses and ______ to wild bees.", a: ["parasites"], ex: "第 4 段：Honeybees can carry viruses and parasites。" },
        { n: 10, q: "Some experts suggest that money should be spent on creating ______ for wild bees.", a: ["nesting habitats", "habitats"], ex: "第 4 段：plant flowers, create nesting habitats and reduce pesticide use。" },
      ] },
      { type: "mc", ins: "Questions 11–13　Choose the correct letter, A, B, C or D.", qs: [
        { n: 11, q: "According to the passage, why did urban beekeeping become popular?", opts: ["A  Honey sold in cities is more expensive.", "B  People wanted to help bees after hearing about their decline.", "C  Cities offered financial support to beekeepers.", "D  Farmers moved their hives into cities."], a: "B", ex: "第 1 段：began partly as a response to widespread reports of honeybee decline … a small contribution to conservation。" },
        { n: 12, q: "What did the London study find?", opts: ["A  Wild bees were spreading disease to honeybees.", "B  Honeybees preferred street trees to garden flowers.", "C  In some areas there were too many hives for the flowers available.", "D  Most urban hives were poorly managed."], a: "C", ex: "第 3 段：the available flowers could no longer support them。" },
        { n: 13, q: "What is the writer's main conclusion?", opts: ["A  Urban beekeeping should be banned.", "B  Cities need to provide enough food for all types of bee.", "C  Wild bees are more valuable than honeybees.", "D  Beekeeping associations have ignored criticism."], a: "B", ex: "最後一句：not to choose between honeybees and wild bees, but to ensure that there are enough flowers for both。" },
      ] },
    ] },

  { id: "rd-02", title: "Artificial Light at Night", min: 20,
    paras: [
      { l: "A", t: "For most of human history, the night sky was dark enough for people to see thousands of stars and the faint band of the Milky Way. Today, more than 80 per cent of the world's population lives under skies polluted by artificial light, and in Europe and North America the figure is close to 99 per cent. Satellite images show that the area of the Earth's surface lit at night grew by around two per cent a year between 2012 and 2016, and ground-based observations suggest that the brightness of the sky is increasing even faster than satellites can detect." },
      { l: "B", t: "One reason for this rapid growth is, ironically, a technology designed to save energy. Light-emitting diodes (LEDs) use far less electricity than older street lamps, so many cities have replaced their lighting systems. Because LEDs are cheap to run, however, councils and businesses have often installed more of them, or left them on for longer, cancelling out much of the expected saving. In addition, many white LEDs emit a large proportion of blue light, which scatters more easily in the atmosphere and therefore brightens the sky over a wider area." },
      { l: "C", t: "The effects on wildlife are well documented. Newly hatched sea turtles, which find the ocean by moving towards the brightest horizon, are frequently drawn inland towards roads and buildings. Millions of migrating birds, which use the stars for navigation, collide with illuminated towers every year. Insects are attracted to street lamps in enormous numbers, where many die from exhaustion or are eaten by predators, and some scientists believe that artificial light is one factor in the widely reported decline of insect populations." },
      { l: "D", t: "Humans are not immune either. Our bodies follow a daily rhythm, known as the circadian rhythm, which is regulated largely by light. In darkness, the brain releases a hormone called melatonin, which helps us to sleep. Exposure to light in the evening, particularly blue light, suppresses melatonin production and can delay sleep. Researchers have linked long-term disruption of the circadian rhythm to a range of health problems, although they stress that the evidence for some of these links is still limited." },
      { l: "E", t: "Unlike many environmental problems, light pollution can be reversed almost immediately. Simple measures include fitting shields so that street lamps point downwards rather than into the sky, using warmer-coloured bulbs that contain less blue light, and dimming or switching off lights late at night when few people are around. A town in southern France that began turning off its street lights between midnight and 5 a.m. reported no increase in crime and saved a significant amount on its electricity bill." },
      { l: "F", t: "Some places have gone further and turned darkness into an attraction. Around the world, more than 200 locations have now been officially recognised as 'dark sky places', where lighting is strictly controlled. Many of these areas report a growth in so-called astro-tourism, as visitors travel specifically to see the night sky. For the communities involved, protecting the dark has become not only an environmental policy but also a source of income." },
    ],
    groups: [
      { type: "match", ins: "Questions 1–6　The passage has six paragraphs, A–F. Choose the correct heading for each paragraph from the list of headings below.",
        opts: ["i  An energy-saving technology with unexpected results", "ii  The economic value of a dark sky", "iii  How artificial light affects animals", "iv  The cost of building new street lamps", "v  The scale of the problem", "vi  Quick and practical solutions", "vii  The impact on human sleep", "viii  Why stars are disappearing from maps"], qs: [
        { n: 1, q: "Paragraph A", a: "v", ex: "全段在講光害的範圍有多大（80%、99%、每年增加 2%）。" },
        { n: 2, q: "Paragraph B", a: "i", ex: "LED 本來為了省電，結果裝更多、開更久、藍光更散射。" },
        { n: 3, q: "Paragraph C", a: "iii", ex: "海龜、候鳥、昆蟲。" },
        { n: 4, q: "Paragraph D", a: "vii", ex: "晝夜節律、褪黑激素、延遲入睡。" },
        { n: 5, q: "Paragraph E", a: "vi", ex: "can be reversed almost immediately，列出簡單做法。" },
        { n: 6, q: "Paragraph F", a: "ii", ex: "觀星旅遊成為收入來源（a source of income）。" },
      ] },
      { type: "gap", ins: "Questions 7–10　Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.", qs: [
        { n: 7, q: "Many white LEDs give off a lot of ______ light, which spreads widely in the atmosphere.", a: ["blue"], ex: "B 段：emit a large proportion of blue light。" },
        { n: 8, q: "Young sea turtles move towards the brightest ______ to find the sea.", a: ["horizon"], ex: "C 段：moving towards the brightest horizon。" },
        { n: 9, q: "Migrating birds rely on the ______ to find their way.", a: ["stars"], ex: "C 段：which use the stars for navigation。" },
        { n: 10, q: "In the dark, the brain produces ______, a hormone that helps people sleep.", a: ["melatonin"], ex: "D 段：a hormone called melatonin。" },
      ] },
      { type: "mc", ins: "Questions 11–13　Choose the correct letter, A, B, C or D.", qs: [
        { n: 11, q: "What does the writer say about ground-based observations?", opts: ["A  They contradict satellite data.", "B  They suggest sky brightness is rising faster than satellites show.", "C  They are less reliable than satellite images.", "D  They were only carried out in Europe."], a: "B", ex: "A 段最後一句：increasing even faster than satellites can detect。" },
        { n: 12, q: "What happened in the French town that switched off its street lights?", opts: ["A  Crime rose slightly.", "B  Residents complained about safety.", "C  It saved money without an increase in crime.", "D  It became an official dark sky place."], a: "C", ex: "E 段：no increase in crime and saved a significant amount on its electricity bill。" },
        { n: 13, q: "What does the writer say about the health effects of light at night?", opts: ["A  They have been fully proven.", "B  Some links still need more evidence.", "C  They only affect children.", "D  They are less serious than the effects on wildlife."], a: "B", ex: "D 段：the evidence for some of these links is still limited。" },
      ] },
    ] },

  { id: "rd-03", title: "The Economics of Repair", min: 20,
    paras: [
      { l: "A", t: "A generation ago, it was common for households to take a broken radio, toaster or pair of shoes to a local repair shop. Today, in most wealthy countries, such shops have largely disappeared, and a faulty device is far more likely to be thrown away and replaced. Economists explain this shift mainly in terms of relative costs. As manufacturing moved to countries with lower wages and production became highly automated, the price of new goods fell steadily. The cost of skilled labour in wealthy countries, by contrast, continued to rise. When a repair costs almost as much as a replacement, few consumers choose to repair." },
      { l: "B", t: "Design has also played a role. Many modern products are assembled with glue rather than screws, use components that are fixed permanently to a single circuit board, or require special tools to open. Manufacturers argue that these choices make devices thinner, lighter and more resistant to water and dust. Critics, however, claim that some companies deliberately make repair difficult in order to encourage customers to buy new models, and that they restrict access to spare parts, manuals and diagnostic software so that only their own authorised service centres can carry out repairs, often at high prices." },
      { l: "C", t: "The environmental consequences are considerable. Electronic waste is one of the fastest-growing waste streams in the world, and only a small proportion of it is formally collected and recycled. Moreover, most of the environmental impact of a smartphone or laptop occurs not while it is being used but when it is manufactured, through the mining of metals and the energy consumed in factories. Extending the life of a device by even one or two years can therefore significantly reduce its overall footprint." },
      { l: "D", t: "In response, a 'right to repair' movement has emerged, campaigning for laws that would require manufacturers to make spare parts and repair information available to independent shops and to consumers themselves. Its supporters have achieved notable successes. The European Union has introduced rules requiring that certain household appliances be designed so that they can be repaired with commonly available tools, and that spare parts remain available for a number of years after a model is discontinued. Several states in the USA have passed similar legislation covering electronic devices and farm equipment." },
      { l: "E", t: "Alongside these legal changes, a grassroots culture of repair has grown. 'Repair cafés', where volunteers with technical skills help members of the public fix their belongings free of charge, began in the Netherlands in 2009 and have since spread to thousands of locations worldwide. Organisers say the events are as much about community as about repair: participants learn how their possessions work and often leave feeling more confident about attempting repairs themselves." },
      { l: "F", t: "Nevertheless, it would be unrealistic to expect repair to replace the purchase of new goods on a large scale. For many consumers, the attraction of the latest model is a stronger influence than either cost or environmental concern, and some older devices are genuinely less energy-efficient than their replacements. What the right to repair can do, its advocates suggest, is give people a real choice. At present, they argue, that choice is too often made for consumers by the way products are designed." },
    ],
    groups: [
      { type: "ynng", ins: "Questions 1–5　Do the following statements agree with the claims of the writer? Write YES, NO or NOT GIVEN.", qs: [
        { n: 1, q: "The main reason repair shops disappeared is that people lost interest in fixing things.", a: "NO", ex: "A 段：經濟學家主要用相對成本解釋（新品便宜、人工變貴），不是失去興趣。" },
        { n: 2, q: "Most of a laptop's environmental impact happens during its production.", a: "YES", ex: "C 段：most of the environmental impact … occurs … when it is manufactured。" },
        { n: 3, q: "Repair cafés have been more successful in the Netherlands than in other countries.", a: "NOT GIVEN", ex: "只說起源於荷蘭、擴展到全球數千處，沒有比較各國成效。" },
        { n: 4, q: "Repair is likely to replace buying new products for most consumers.", a: "NO", ex: "F 段：it would be unrealistic to expect repair to replace the purchase of new goods on a large scale。" },
        { n: 5, q: "Product design currently limits consumers' freedom to choose repair.", a: "YES", ex: "F 段最後：that choice is too often made for consumers by the way products are designed。" },
      ] },
      { type: "match", ins: "Questions 6–9　Which paragraph contains the following information? Write the correct letter, A–F.",
        opts: ["A", "B", "C", "D", "E", "F"], qs: [
        { n: 6, q: "a manufacturer's justification for a design choice", a: "B", ex: "Manufacturers argue that these choices make devices thinner, lighter and more resistant to water and dust。" },
        { n: 7, q: "examples of legislation in two different regions", a: "D", ex: "歐盟規範與美國數州的法律。" },
        { n: 8, q: "a reference to the social benefits of repair events", a: "E", ex: "as much about community as about repair。" },
        { n: 9, q: "a reason why replacing an old device may sometimes be better", a: "F", ex: "some older devices are genuinely less energy-efficient than their replacements。" },
      ] },
      { type: "mc", ins: "Questions 10–13　Choose the correct letter, A, B, C or D.", qs: [
        { n: 10, q: "According to paragraph A, which change made new goods cheaper?", opts: ["A  Higher wages in wealthy countries", "B  Production moving to lower-wage countries", "C  A fall in the number of repair shops", "D  Government subsidies for manufacturers"], a: "B", ex: "As manufacturing moved to countries with lower wages and production became highly automated, the price of new goods fell。" },
        { n: 11, q: "What do critics say about some manufacturers?", opts: ["A  They use glue because it is cheaper than screws.", "B  They make repair hard to increase sales of new products.", "C  They do not have enough authorised service centres.", "D  They produce devices that break easily."], a: "B", ex: "deliberately make repair difficult in order to encourage customers to buy new models。" },
        { n: 12, q: "What does the EU require for certain household appliances?", opts: ["A  They must be repaired only by authorised centres.", "B  They must be recycled after a set number of years.", "C  Spare parts must remain available for some years.", "D  They must be sold with repair tools."], a: "C", ex: "spare parts remain available for a number of years after a model is discontinued。" },
        { n: 13, q: "Which is the best title for the passage?", opts: ["A  Why Repair Shops Will Return", "B  The History of Electronic Waste", "C  Costs, Design and the Fight to Fix Things", "D  How to Repair Your Own Devices"], a: "C", ex: "全文：成本（A）、設計（B）、環境（C）、維修權運動（D、E）、限制（F）。" },
      ] },
    ] },
],

/* ---------- 官方免費練習（聽力有音檔） ---------- */
links: [
  { name: "IELTS 官方：學術組樣題（四項都有，含範文）", url: "https://ielts.org/take-a-test/preparation-resources/sample-test-questions/academic-test", note: "官方範例題目與參考答案，熟悉題型用。" },
  { name: "British Council：學術組免費模擬測驗", url: "https://takeielts.britishcouncil.org/prepare/ielts-free-practice-mock-tests/academic", note: "聽、說、讀、寫整套練習，附答案。" },
  { name: "British Council：電腦考聽力練習", url: "https://takeielts.britishcouncil.org/take-ielts/prepare/free-ielts-english-practice-tests/ielts-on-computer/practice-tests/listening", note: "跟電腦考同樣的介面，考前一定要做一次。" },
  { name: "British Council：學術組閱讀樣題（各題型）", url: "https://takeielts.britishcouncil.org/take-ielts/prepare/sample-test-questions/reading/academic", note: "依題型分：選擇、是非、填空、表格。" },
  { name: "British Council：電腦考體驗測驗（Familiarisation test）", url: "https://takeielts.britishcouncil.org/ielts-free-practice-mock-tests/ielts-familiarisation-test", note: "完整模擬電腦考流程。" },
  { name: "IDP：學術組免費練習（依題型，附音檔與答案）", url: "https://ielts.idp.com/srilanka/prepare/ielts-academic-practice-test", note: "聽力依題型分（筆記、句子、表格填空…），可下載答案。" },
],
};
