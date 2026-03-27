import streamlit as st
import pandas as pd
from datetime import date
import os
Данные = {
    'Материалы': [],
    'Изделья': [] }
Ресурсы = {'уголь': 1, 'кожа': 2,'железная руда': 1.25, 'глина': 0.25, 'глиненная форма 1': 0.5, 'глиненная обоженная форма 10': 0.6, 'железный слиток': 2.31, 'стальной слиток': 9.24, 'золотая руда': 20, 'золотой слиток': 41.6, 'дракоценный камень': 7, 'Кожа': 2, 'Ткань': 1.5}
st.title('Продажа ресурсов')
Процент = st.multiselect('Ресурсы:', options = list(Ресурсы.keys()))

if Процент:
    st.write("Для вас:")
    кол = {}
    общая = 0
    for ресурс in Процент:
        Количество = st.number_input('Количество ресурсов:', min_value=0, value=1, key=f"кол_{ресурс}")
        кол[ресурс] = Количество
        if Количество > 0:
            Стоимость = Ресурсы[ресурс] * Количество / 2 
            st.write(f"- **{ресурс}**: ({Количество} шт.): {round(Стоимость, 10)}")
            общая += Стоимость
    if общая > 0:
        st.write(f"Общая цена: {round(общая)}")
    else:
        st.write('Выберите хоть 1 тип ресурсов')
    st.write('Вы выбрали', len(Процент), 'тип ресурса')
else:
    st.info("Выбирайте")

Изделья = {'Шестерня': 11.55, 'Кольчужное полотно': 6.93, 'Кожанный ремешок': 6.31, 'Железная пластина': 9.24, 'Заклепка': 4.62, 'Малая железная пластина': 2.31, 'Железный наплечник': 11.55, 'Кожа': 2, 'Ткань': 1.5, 'Дерево': 1, 'Стальной слиток': 9.24, 'Железный слиток': 2.31}
st.title('Расчет цены')
Выбор = st.multiselect('Изделья:', options = list(Изделья.keys()))

if Выбор:
    st.write('Вы выбрали:')
    кол = {}
    общая = 0 
    for изделья in Выбор:
        Количества = st.number_input('Количество:', min_value=0, value=1, key=f"кол_{изделья}")
        кол[изделья] = Количества
        if Количества > 0:
            Sell = Изделья[изделья] * Количества * 1.2
            st.write(f"- **{изделья}**: ({Количества} шт.): {round(Sell, 10)}")
            общая += Sell
    if общая > 0:
        st.write(f"Общая цена за изделье: {round(общая)}")
    else:
        st.write("Выберите хоть 1 тип изделья")
else:
    st.info('Выбирайте')
with st.expander("Скупка"):
    Фраза = f"""[head=1][color=#8B4513]ᛘ Кузня «Замок» ᛘ[/color][/head]
[bolditalic]Мастер Дэвид покупает сырьё. Цены за единицу.[/bolditalic]

[head=2][color=#D2691E]Скуплю:[/color][/head]

[bullet] [bold][color=#2F4F4F]Уголь/Древесина[/color][/bold] — [color=#32CD32][bold]0.5[/bold] ревентов[/color].
[bullet] [bold][color=#B8860B]Железная руда[/color][/bold] — [color=#32CD32][bold]0.63[/bold] ревентов[/color].
[bullet] [bold][color=#8B4513]Глина[/color][/bold] — [color=#32CD32][bold]0.13[/bold] ревентов[/color].
[bullet] [bold][color=#A0522D]Глиняная форма[/color][/bold] (простая) — [color=#32CD32][bold]0.25[/bold] ревентов[/color].
[bullet] [bold][color=#D2691E]Глиняная форма[/color][/bold] (обожжённая) — [color=#32CD32][bold]0.3[/bold] ревентов[/color].
[---]
[bullet] [bold][color=#808080]Железный слиток[/color][/bold] — [color=#32CD32][bold]1.16[/bold] ревентов[/color].
[bullet] [bold][color=#C0C0C0]Стальной слиток[/color][/bold] — [color=#32CD32][bold]4.62[/bold] ревентов[/color].
[bullet] [bold][color=#FFD700]Золотая руда[/color][/bold] — [color=#32CD32][bold]10.0[/bold] ревентов[/color].
[bullet] [bold][color=#FFD700]Золотой слиток[/color][/bold] — [color=#32CD32][bold]20.8[/bold] ревентов[/color].
[bullet] [bold][color=#FF69B4]Дракоценный камень[/color][/bold] — [color=#32CD32][bold]3.5[/bold] ревентов[/color].
[---]
[bullet] [bold][color=#DEB887]Ткань[/color][/bold] — [color=#32CD32][bold]0.75[/bold] ревентов[/color].
[bullet] [bold][color=#8B4513]Кожа[/color][/bold] — [color=#32CD32][bold]1.0[/bold] ревентов[/color].

[color=tan][bold]>[/bold] В [bold]«Замок»[/bold] ценим и малые поставки, но за верность и объём — особая благодарность. [italic]Приносите — рассчитаем честно![/italic][/color]

[head=2][color=#D2691E]Изготовлю:[/color][/head]
[italic]Цена изделия зависит от вложенных ресурсов.[/italic]

[bullet] [bold]Шестеренка[/bold] — [color=#32CD32][bold]13.86[/bold][/color]
[bullet] [bold]Кольчужное полотно[/bold] — [color=#32CD32][bold]8.316[/bold][/color]
[bullet] [bold]Кожаный ремешок[/bold] — [color=#32CD32][bold]7.572[/bold][/color]
[bullet] [bold]Железная пластина[/bold] — [color=#32CD32][bold]11.088[/bold][/color]
[bullet] [bold]Заклепка[/bold] — [color=#32CD32][bold]5.544[/bold][/color]
[bullet] [bold]Малая железная пластина[/bold] — [color=#32CD32][bold]2.772[/bold][/color]
[bullet] [bold]Железный наплечник[/bold] — [color=#32CD32][bold]13.86[/bold][/color]
[---]
[bullet] [bold][color=#8B4513]Кожа[/color][/bold] — [color=#32CD32][bold]2.4[/bold][/color]
[bullet] [bold][color=#DEB887]Ткань[/color][/bold]  — [color=#32CD32][bold]1.8[/bold][/color]
[bullet] [bold][color=#2F4F4F]Древесина[/color][/bold] (обработка) — [color=#32CD32][bold]1.2[/bold][/color]
[---]
[bullet] [bold][color=#C0C0C0]Стальной слиток[/color][/bold] (плавка) — [color=#32CD32][bold]11.088[/bold][/color]
[bullet] [bold][color=#808080]Железный слиток[/color][/bold] (плавка) — [color=#32CD32][bold]2.772[/bold][/color]"""
    st.code(Фраза, language=None)