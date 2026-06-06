import streamlit as st
from config import generate_persona, client

st.set_page_config(
    page_title="Prompt Persona",
    layout="centered"
)

st.title("Prompt Persona")
st.caption("Генератор system prompt для любой персоны")
st.divider()

role = st.text_input(
    "Роль",
    placeholder="например: финансовый советник, Python разработчик, шеф-повар"
)

task = st.text_area(
    "Задача",
    placeholder="например: помогать пользователям с инвестициями на российском рынке",
    height=100
)

tone = st.selectbox(
    "Тон общения",
    ["Профессиональный", "Дружелюбный", "Краткий и прямой", "Формальный", "Неформальный"]
)

if st.button("Сгенерировать персону", use_container_width=True):
    if not role or not task:
        st.warning("Заполни поля Роль и Задача")
    else:
        with st.spinner("Генерирую персону..."):
            st.session_state.persona = generate_persona(role, task, tone)

if "persona" in st.session_state:
    st.subheader("Сгенерированный system prompt")
    st.text_area("", value=st.session_state.persona, height=300, label_visibility="collapsed")

    st.divider()

    # Тест персоны
    st.subheader("Протестировать персону")
    test_message = st.text_input(
        "Напиши сообщение для персоны",
        placeholder="например: Стоит ли вкладывать в акции?"
    )

    if st.button("Отправить", use_container_width=True):
        if test_message:
            with st.spinner("Отвечаю..."):
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": st.session_state.persona},
                        {"role": "user", "content": test_message}
                    ],
                    temperature=0.7
                )
                st.session_state.answer = response.choices[0].message.content

    if "answer" in st.session_state:
        st.subheader("Ответ персоны")
        st.write(st.session_state.answer)