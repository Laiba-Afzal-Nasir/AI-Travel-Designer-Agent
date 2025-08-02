# 🧳 AI Travel Designer Agent

Yeh ek smart travel planning project hai jo tumhare **mood aur interests** ke basis pe tumhare liye:

1. Best destination choose karta hai,
2. Flights aur hotels suggest karta hai,
3. Aur finally, attractions aur local food ideas deta hai.

Sab kuch hota hai **AI agents** ke coordination ke through!

---

## 🎯 Objective

Is project ka goal hai:
- Ek user-friendly travel planner banana
- Jisme agents tumhare preferences ke basis pe pura trip plan kar sakein
- Flights, hotels, attractions sab kuch ek jagah pe mile

---

## ⚙️ Kaise Kaam Karta Hai (Agent Workflow)

1. **User** apna mood aur interest deta hai (jaise: *"relax and yoga"*)
2. **Destination Agent** decide karta hai best destination (Bali, Rome, Queenstown, Barcelona)
3. **Booking Agent** us destination ke liye flights aur hotels suggest karta hai
4. **Explore Agent** wahan ke attractions aur food batata hai

---

## 🧠 Agents Overview

### 🗺️ `Destination Agent`
- Tumhare mood aur interest ke base pe ek destination suggest karta hai
- Example interests: yoga, hiking, reading, cooking, photography, sports

### ✈️ `Booking Agent`
- Tools use karta hai (`get_flights`, `suggest_hotels`)
- Flights aur hotels ki mock options return karta hai

### 🍲 `Explore Agent`
- Destination ke famous tourist spots aur food options batata hai

### 🤖 `Main Agent`
- Ye coordinator agent hai
- User se mood & interest puchhta hai
- Baaki agents ko step-by-step handoff karta hai

---

## 🛠️ Tools (Mock APIs)

### `get_flights(destination: str)`
- Destination ke liye flight options return karta hai
- Example output:
```json
[
  {"airline": "SkyJet", "price": 420, "duration": "6h"},
  {"airline": "AeroFly", "price": 390, "duration": "5h 30m"}
]