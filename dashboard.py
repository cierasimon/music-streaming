import pandas as pd
import psycopg2
import streamlit as st
st.set_page_config(page_title='Music Pulse', layout='wide')
st.title('Music Pulse | Live listening analytics')
st.caption('Simulated listening events • Kafka → PostgreSQL → Streamlit')
@st.fragment(run_every='2s')
def live():
    with psycopg2.connect(host='db', dbname='music', user='music', password='music') as conn:
        events = pd.read_sql_query('SELECT * FROM events ORDER BY timestamp', conn)
        stats = pd.read_sql_query('SELECT * FROM genre_stats ORDER BY streams DESC', conn)
    conn.close()
    if events.empty:
        st.info('Waiting for listening events...')
        return
    a,b,c = st.columns(3)
    a.metric('Total streams', len(events))
    b.metric('Listening minutes', round(events.played_seconds.sum()/60,1))
    c.metric('Skip rate', f'{events.skipped.mean():.1%}')
    st.subheader('Streams per minute')
    st.line_chart(events.groupby(pd.to_datetime(events.timestamp,utc=True).dt.floor('min')).size())
    st.subheader('Streams by track')
    st.bar_chart(events.groupby('track').size())
    st.subheader('Live genre statistics — stream processor')
    if not stats.empty:
        stats['skip_rate_percent'] = 100*stats.skips/stats.streams
        st.bar_chart(stats.set_index('genre')['streams'])
        st.dataframe(stats, hide_index=True)
    st.subheader('Latest events')
    st.dataframe(events.tail(10).iloc[::-1], hide_index=True)
live()
