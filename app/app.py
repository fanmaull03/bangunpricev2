import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# ── Config ────────────────────────────────────────────────────────────────────
BASE_PATH = 'G:/My Drive/bangunprice'
DATA_PATH = f'{BASE_PATH}/data/processed/bangunprice_prepared.csv'
FORECAST_PATH = f'{BASE_PATH}/outputs/forecast_terbaik.csv'
EVAL_PATH = f'{BASE_PATH}/outputs/evaluasi_model.csv'

st.set_page_config(
    page_title='BangunPrice',
    page_icon='🏗️',
    layout='wide'
)

st.set_page_config(
    page_title='BangunPrice',
    page_icon='🏗️',
    layout='wide'
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1565C0 0%, #0D47A1 100%) !important;
    padding-top: 1rem;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}
section[data-testid="stSidebar"] .stRadio label {
    background: rgba(255,255,255,0.1);
    border-radius: 8px;
    padding: 6px 12px;
    margin: 2px 0;
    transition: background 0.2s;
}
section[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,0.2);
}

/* ── CSS Variables untuk dark/light mode ── */
:root {
    --card-bg: white;
    --card-border: #E3E8EF;
    --card-text-secondary: #5A6A85;
    --card-text-primary: #1A237E;
    --card-accent: #1565C0;
    --plot-bg: white;
}

@media (prefers-color-scheme: dark) {
    :root {
        --card-bg: #1E2A3A;
        --card-border: #2E3F55;
        --card-text-secondary: #8FA3BC;
        --card-text-primary: #90CAF9;
        --card-accent: #42A5F5;
        --plot-bg: #1E2A3A;
    }
}

/* ── Deteksi dark mode Streamlit ── */
[data-theme="dark"] {
    --card-bg: #1E2A3A;
    --card-border: #2E3F55;
    --card-text-secondary: #8FA3BC;
    --card-text-primary: #90CAF9;
    --card-accent: #42A5F5;
    --plot-bg: #1E2A3A;
}

/* ── HTML Cards (pakai CSS variables) ── */
.bp-card {
    background: var(--card-bg) !important;
    border: 1px solid var(--card-border) !important;
    border-top: 4px solid var(--card-accent) !important;
    border-radius: 12px !important;
    padding: 20px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08) !important;
    margin-bottom: 8px;
}
.bp-card-label {
    color: var(--card-text-secondary) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}
.bp-card-value {
    color: var(--card-accent) !important;
    font-size: 32px !important;
    font-weight: 700 !important;
}
.bp-card-value-sm {
    color: var(--card-accent) !important;
    font-size: 22px !important;
    font-weight: 700 !important;
}

/* ── Card semantic overrides ── */
.bp-card.danger {
    --card-border: #FFCDD2 !important;
    --card-accent: #E53935 !important;
}
.bp-card.success {
    --card-border: #C8E6C9 !important;
    --card-accent: #43A047 !important;
}
.bp-card.warning {
    --card-border: #FFF9C4 !important;
    --card-accent: #F9A825 !important;
}
[data-theme="dark"] .bp-card.danger {
    --card-border: #5C2525 !important;
    --card-accent: #EF5350 !important;
}
[data-theme="dark"] .bp-card.success {
    --card-border: #1B4D3E !important;
    --card-accent: #66BB6A !important;
}
[data-theme="dark"] .bp-card.warning {
    --card-border: #5D4037 !important;
    --card-accent: #FFCA28 !important;
}


/* ── Material input card ── */
.bp-material-card {
    background: var(--card-bg) !important;
    border: 1px solid var(--card-border) !important;
    border-left: 4px solid var(--card-accent) !important;
    border-radius: 8px !important;
    padding: 12px 16px !important;
    margin-bottom: 8px;
}
.bp-material-name {
    font-weight: 600;
    color: var(--card-text-primary) !important;
    font-size: 14px;
}
.bp-material-price {
    color: var(--card-text-secondary) !important;
    font-size: 12px;
}

/* ── Metric container ── */
div[data-testid="metric-container"] {
    background: var(--card-bg) !important;
    border: 1px solid var(--card-border) !important;
    border-top: 4px solid #1565C0 !important;
    border-radius: 12px !important;
    padding: 20px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08) !important;
}

/* ── Typography ── */
h1 { color: #1565C0 !important; font-weight: 700 !important;
     border-bottom: 3px solid #1565C0; padding-bottom: 8px; }
h2 { color: var(--card-text-primary) !important; font-weight: 600 !important; }

/* ── Dataframe ── */
div[data-testid="stDataFrame"] {
    border-radius: 10px; overflow: hidden;
    border: 1px solid var(--card-border);
}

/* ── Expander ── */
div[data-testid="stExpander"] {
    border: 1px solid var(--card-border) !important;
    border-radius: 10px !important;
}

/* ── Divider ── */
hr { border-color: var(--card-border); }

/* ── Button ── */
div.stButton > button {
    background: #1565C0; color: white;
    border-radius: 8px; border: none;
    padding: 8px 20px; font-weight: 500;
}
div.stButton > button:hover { background: #0D47A1; }
</style>
""", unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=['tanggal'])
    forecast = pd.read_csv(FORECAST_PATH, parse_dates=['tanggal'])
    eval_df = pd.read_csv(EVAL_PATH)
    return df, forecast, eval_df

df, forecast, eval_df = load_data()

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.image('https://img.icons8.com/fluency/96/building.png', width=80)
st.sidebar.title('BangunPrice')
st.sidebar.caption('Prediksi Harga Material Bangunan\nBanyumas & Purbalingga')
st.sidebar.divider()

menu = st.sidebar.radio('Navigasi', [
    '🏠 Beranda',
    '📈 Tren Harga',
    '🔮 Prediksi',
    '🧮 Simulasi Anggaran',
    '💡 Rekomendasi',
])

# ── Beranda ───────────────────────────────────────────────────────────────────
if menu == '🏠 Beranda':
    st.title('🏗️ BangunPrice')
    st.subheader('Sistem Prediksi Harga Material Bangunan — Banyumas & Purbalingga')
    st.divider()

    # Metric pakai HTML card supaya tidak terpotong
    tgl_min = df['tanggal'].min().strftime('%b %Y')
    tgl_max = df['tanggal'].max().strftime('%b %Y')
    mape_avg = eval_df[eval_df['model']=='ARIMA']['MAPE'].mean()

    st.markdown(f"""
    <div style="display:flex; gap:16px; margin-bottom:24px;">
        <div class="bp-card" style="flex:1;">
            <div class="bp-card-label">Komoditas</div>
            <div class="bp-card-value">{df['komoditas'].nunique()}</div>
        </div>
        <div class="bp-card" style="flex:1;">
            <div class="bp-card-label">Kabupaten</div>
            <div class="bp-card-value">{df['kabupaten'].nunique()}</div>
        </div>
        <div class="bp-card" style="flex:1;">
            <div class="bp-card-label">Periode Data</div>
            <div class="bp-card-value-sm">{tgl_min} – {tgl_max}</div>
        </div>
        <div class="bp-card" style="flex:1;">
            <div class="bp-card-label">Rata-rata MAPE ARIMA</div>
            <div class="bp-card-value">{mape_avg:.2f}%</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


    st.divider()
    st.subheader('Tentang Proyek')
    st.markdown('''
    **BangunPrice** adalah sistem prediksi harga material bangunan berbasis machine learning
    yang dikembangkan untuk membantu masyarakat dan pelaku konstruksi di Kabupaten Banyumas
    dan Purbalingga dalam merencanakan anggaran pembangunan.

    **Model yang digunakan:** ARIMA (1,1,1) — rata-rata MAPE 2.07%

    **Sumber data:**
    - 📋 MAS PETRUK — Survei Harga Material Bangunan (2021–2025)
    - 📊 IHPB BPS — Indeks Harga Perdagangan Besar (2024–2026)
    ''')

    st.divider()
    st.subheader('Performa Model per Komoditas')
    arima_eval = eval_df[eval_df['model'] == 'ARIMA'][['komoditas','kabupaten','MAPE']].copy()
    arima_eval['Status'] = arima_eval['MAPE'].apply(
        lambda x: '✅ Baik' if x < 5 else ('⚠️ Cukup' if x < 10 else '❌ Kurang')
    )
    st.dataframe(arima_eval, use_container_width=True, hide_index=True)
    with st.expander('ℹ️ Apa arti status ini?'):
        st.markdown('''
        Status menunjukkan tingkat akurasi model ARIMA dalam memprediksi harga,
        diukur menggunakan **MAPE** (Mean Absolute Percentage Error) — rata-rata persentase selisih
        antara harga prediksi dan harga aktual.

        | Status | MAPE | Arti |
        |---|---|---|
        | ✅ Baik | < 5% | Prediksi meleset kurang dari 5% dari harga aktual — sangat bisa diandalkan |
        | ⚠️ Cukup | 5% – 10% | Prediksi meleset 5–10% — masih wajar untuk perencanaan anggaran |
        | ❌ Kurang | > 10% | Prediksi meleset lebih dari 10% — perlu data lebih banyak |

        **Contoh:** MAPE 7.78% pada harga Rp 300.000 berarti prediksi bisa meleset sekitar
        **Rp 23.000** — masih cukup aman untuk estimasi anggaran konstruksi.

        > 💡 Secara keseluruhan, rata-rata MAPE ARIMA proyek ini adalah **2.07%** —
        > jauh di bawah threshold 10% yang ditetapkan di proposal.
        ''')

# ── Tren Harga ────────────────────────────────────────────────────────────────
elif menu == '📈 Tren Harga':
    st.title('📈 Tren Harga Material')
    st.divider()

    col1, col2 = st.columns(2)
    komoditas = col1.selectbox('Komoditas', sorted(df['komoditas'].unique()))
    kabupaten = col2.selectbox('Kabupaten', ['banyumas', 'purbalingga', 'keduanya'])

    df_plot = df[df['komoditas'] == komoditas].copy()
    satuan = df_plot['satuan'].iloc[0]

    if kabupaten == 'keduanya':
        fig = px.area(df_plot, x='tanggal', y='harga', color='kabupaten',
                      title=f'Tren Harga — {komoditas}',
                      labels={'harga': f'Harga (Rp/{satuan})', 'tanggal': 'Bulan', 'kabupaten': 'Kabupaten'},
                      markers=True, color_discrete_map={
                          'banyumas': '#1565C0', 'purbalingga': '#FF9800'
                      })
    else:
        df_plot = df_plot[df_plot['kabupaten'] == kabupaten]
        fig = px.area(df_plot, x='tanggal', y='harga',
                      title=f'Tren Harga — {komoditas} ({kabupaten.title()})',
                      labels={'harga': f'Harga (Rp/{satuan})', 'tanggal': 'Bulan'},
                      markers=True, color_discrete_sequence=['#1565C0'])

    fig.update_layout(
        hovermode='x unified',
        yaxis=dict(tickformat=',.0f', tickprefix='Rp '),
    )
    fig.update_traces(line=dict(width=2.5))
    st.plotly_chart(fig, use_container_width=True)

    # Statistik ringkas
    if kabupaten != 'keduanya':
        col1, col2, col3 = st.columns(3)
        col1.metric('Harga Terendah', f"Rp {df_plot['harga'].min():,.0f}")
        col2.metric('Harga Tertinggi', f"Rp {df_plot['harga'].max():,.0f}")
        col3.metric('Harga Terakhir', f"Rp {df_plot['harga'].iloc[-1]:,.0f}")
        st.divider()

    # Tabel rapi
    st.subheader('Data Historis')
    df_tabel = df_plot[['tanggal','harga','satuan','is_observasi']].copy()
    df_tabel['tanggal'] = df_tabel['tanggal'].dt.strftime('%b %Y')
    df_tabel['harga'] = df_tabel['harga'].apply(lambda x: f'Rp {x:,.0f}')
    df_tabel['is_observasi'] = df_tabel['is_observasi'].apply(
        lambda x: '✅ Asli' if x else '〰️ Interpolasi'
    )
    df_tabel.columns = ['Bulan', 'Harga', 'Satuan', 'Jenis Data']
    st.dataframe(df_tabel.sort_values('Bulan', ascending=False),
                 use_container_width=True, hide_index=True)

# ── Prediksi ──────────────────────────────────────────────────────────────────
elif menu == '🔮 Prediksi':
    st.title('🔮 Prediksi Harga 6 Bulan ke Depan')
    st.caption('Model: ARIMA (1,1,1) — Rata-rata MAPE 2.07%')
    st.divider()

    col1, col2 = st.columns(2)
    komoditas = col1.selectbox('Komoditas', sorted(forecast['komoditas'].unique()))
    kabupaten = col2.selectbox('Kabupaten', ['banyumas', 'purbalingga'])

    hist = df[(df['komoditas'] == komoditas) & (df['kabupaten'] == kabupaten)].copy()
    pred = forecast[(forecast['komoditas'] == komoditas) & (forecast['kabupaten'] == kabupaten)].copy()
    satuan = hist['satuan'].iloc[0]

    last_data  = hist['tanggal'].max()
    first_pred = pred['tanggal'].min()
    last_pred  = pred['tanggal'].max()

    # ── Info konteks ──
    if last_data < pd.Timestamp('2025-01-01'):
        st.warning(
            f'⚠️ **Catatan:** Data terakhir yang tersedia untuk **{komoditas}** '
            f'adalah **{last_data.strftime("%B %Y")}**. '
            f'Prediksi dihitung mulai {first_pred.strftime("%B %Y")} hingga '
            f'{last_pred.strftime("%B %Y")} berdasarkan data tersebut. '
            f'Akurasi dapat meningkat jika data terbaru tersedia.'
        )
    else:
        st.info(
            f'ℹ️ Data terkini tersedia hingga **{last_data.strftime("%B %Y")}**. '
            f'Prediksi mencakup {first_pred.strftime("%B %Y")} – {last_pred.strftime("%B %Y")}.'
        )

    # ── Grafik ──
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=hist['tanggal'], y=hist['harga'],
        mode='lines', name='Historis',
        line=dict(color='#1565C0', width=2.5),
        fill='tozeroy', fillcolor='rgba(21,101,192,0.08)'
    ))
    fig.add_trace(go.Scatter(
        x=pred['tanggal'], y=pred['harga_pred'],
        mode='lines+markers', name='Prediksi',
        line=dict(color='#FF9800', width=2.5, dash='dash'),
        fill='tozeroy', fillcolor='rgba(255,152,0,0.08)',
        marker=dict(size=8, symbol='circle')
    ))
    fig.update_layout(
        title=f'Prediksi Harga — {komoditas} ({kabupaten.title()})',
        xaxis_title='Bulan',
        yaxis_title=f'Harga (Rp/{satuan})',
        hovermode='x unified',
        yaxis=dict(tickformat=',.0f', tickprefix='Rp '),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    st.plotly_chart(fig, use_container_width=True)

    # ── Metric ringkas ──
    harga_skrg = hist['harga'].iloc[-1]
    harga_akhir_pred = pred['harga_pred'].iloc[-1]
    delta = harga_akhir_pred - harga_skrg
    delta_pct = (delta / harga_skrg) * 100

    col1, col2, col3 = st.columns(3)
    col1.metric('Harga Terakhir', f"Rp {harga_skrg:,.0f}")
    col2.metric('Prediksi Bulan Terakhir', f"Rp {harga_akhir_pred:,.0f}",
                delta=f"{delta:+,.0f} ({delta_pct:+.1f}%)")
    mape_val = eval_df[(eval_df['komoditas']==komoditas) &
                       (eval_df['kabupaten']==kabupaten) &
                       (eval_df['model']=='ARIMA')]['MAPE'].values
    if len(mape_val) > 0:
        col3.metric('MAPE Model', f"{mape_val[0]:.2f}%")
    st.divider()

    # ── Tabel prediksi ──
    st.subheader('Tabel Prediksi')
    pred_tabel = pred[['tanggal','harga_pred']].copy()
    pred_tabel['perubahan'] = pred_tabel['harga_pred'].diff()
    pred_tabel['perubahan'] = pred_tabel['perubahan'].apply(
        lambda x: f'▲ Rp {x:,.0f}' if x > 0 else (f'▼ Rp {abs(x):,.0f}' if x < 0 else '-') if pd.notna(x) else '-'
    )
    pred_tabel['tanggal'] = pred_tabel['tanggal'].dt.strftime('%B %Y')
    pred_tabel['harga_pred'] = pred_tabel['harga_pred'].apply(lambda x: f'Rp {x:,.0f}')
    pred_tabel.columns = ['Bulan', 'Prediksi Harga (Rp)', 'Perubahan']
    st.dataframe(pred_tabel, use_container_width=True, hide_index=True)

    # ── Expander ──
    with st.expander('ℹ️ Tentang prediksi ini'):
        st.markdown(f'''
        - **Model:** ARIMA (1,1,1)
        - **Data training:** {hist["tanggal"].min().strftime("%B %Y")} – {last_data.strftime("%B %Y")} ({len(hist)} bulan)
        - **Horizon prediksi:** 6 bulan
        - **MAPE model ini:** {mape_val[0]:.2f}% ({"✅ Baik" if mape_val[0] < 5 else "⚠️ Cukup"})
        - Prediksi bersifat estimasi berdasarkan pola historis. Harga aktual dapat berbeda akibat faktor eksternal.
        ''')

# ── Simulasi Anggaran ─────────────────────────────────────────────────────────
elif menu == '🧮 Simulasi Anggaran':
    st.title('🧮 Simulasi Anggaran Material')
    st.divider()

    kabupaten = st.selectbox('Kabupaten', ['banyumas', 'purbalingga'])
    st.markdown('Masukkan estimasi kebutuhan material untuk menghitung total anggaran konstruksi.')
    st.divider()

    komoditas_list = sorted(forecast['komoditas'].unique())
    total = 0
    rows = []

    # Layout 2 kolom untuk input material
    col_kiri, col_kanan = st.columns(2)
    for i, kom in enumerate(komoditas_list):
        pred_harga = forecast[
            (forecast['komoditas'] == kom) &
            (forecast['kabupaten'] == kabupaten)
        ]['harga_pred'].mean()

        satuan = df[df['komoditas'] == kom]['satuan'].iloc[0]
        target_col = col_kiri if i % 2 == 0 else col_kanan

        with target_col:
            st.markdown(f"""
            <div class="bp-material-card">
                <div class="bp-material-name">{kom}</div>
                <div class="bp-material-price">Rp {pred_harga:,.0f} / {satuan}</div>
            </div>
            """, unsafe_allow_html=True)
            qty = st.number_input(
                f'Jumlah ({satuan})', min_value=0.0, step=1.0,
                key=f'qty_{kom}', label_visibility='collapsed'
            )

        if qty > 0:
            subtotal = qty * pred_harga
            total += subtotal
            rows.append({
                'Material'          : kom,
                'Satuan'            : satuan,
                'Jumlah'            : f'{qty:,.0f}',
                'Harga Satuan (Rp)' : f'Rp {pred_harga:,.0f}',
                'Subtotal (Rp)'     : f'Rp {subtotal:,.0f}',
            })

    st.divider()

    if rows:
        st.subheader('Rincian Anggaran')
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        # Total dengan styling menonjol
        st.markdown(f"""
        <div style="background:linear-gradient(135deg, #1565C0, #0D47A1);
                    border-radius:12px; padding:24px 32px; margin-top:16px; text-align:center;">
            <div style="color:rgba(255,255,255,0.8); font-size:14px; margin-bottom:4px;">
                💰 Total Estimasi Anggaran
            </div>
            <div style="color:white; font-size:40px; font-weight:700;">
                Rp {total:,.0f}
            </div>
            <div style="color:rgba(255,255,255,0.7); font-size:12px; margin-top:8px;">
                Berdasarkan prediksi harga ARIMA · {kabupaten.title()}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.caption('⚠️ Estimasi ini bersifat indikatif berdasarkan prediksi model. Harga aktual dapat berbeda.')
    else:
        st.markdown("""
        <div style="text-align:center; padding:40px; color:#5A6A85;">
            <div style="font-size:48px;">🧱</div>
            <div style="font-size:16px; margin-top:8px;">Masukkan jumlah material di atas untuk menghitung estimasi anggaran</div>
        </div>
        """, unsafe_allow_html=True)

# ── Rekomendasi ───────────────────────────────────────────────────────────────
elif menu == '💡 Rekomendasi':
    st.title('💡 Rekomendasi Waktu Pembelian')
    st.divider()

    kabupaten = st.selectbox('Kabupaten', ['banyumas', 'purbalingga'])
    st.markdown('Rekomendasi berdasarkan tren prediksi harga 6 bulan ke depan.')
    st.divider()

    BULAN_ID = {
        'January':'Januari','February':'Februari','March':'Maret',
        'April':'April','May':'Mei','June':'Juni','July':'Juli',
        'August':'Agustus','September':'September','October':'Oktober',
        'November':'November','December':'Desember'
    }

    rekomendasi = []
    for kom in sorted(forecast['komoditas'].unique()):
        pred = forecast[
            (forecast['komoditas'] == kom) &
            (forecast['kabupaten'] == kabupaten)
        ].sort_values('tanggal')

        if len(pred) < 2:
            continue

        harga_awal  = pred['harga_pred'].iloc[0]
        harga_akhir = pred['harga_pred'].iloc[-1]
        tren        = harga_akhir - harga_awal
        pct         = (tren / harga_awal) * 100

        if pct <= -1:
            status       = '🟢 Tunggu'
            keterangan   = 'Harga diprediksi turun'
            bulan_en     = pred.loc[pred['harga_pred'].idxmin(), 'tanggal'].strftime('%B %Y')
        elif pct >= 1:
            status       = '🔴 Beli Sekarang'
            keterangan   = 'Harga diprediksi naik'
            bulan_en     = pred['tanggal'].iloc[0].strftime('%B %Y')
        else:
            status       = '🟡 Stabil'
            keterangan   = 'Tidak ada urgensi'
            bulan_en     = '-'

        # Terjemahkan bulan ke Indonesia
        if bulan_en != '-':
            bulan_split = bulan_en.split(' ')
            bulan_id    = BULAN_ID.get(bulan_split[0], bulan_split[0])
            bulan_terbaik = f'{bulan_id} {bulan_split[1]}'
        else:
            bulan_terbaik = '-'

        rekomendasi.append({
            'kom': kom, 'pct': pct,
            'status': status, 'keterangan': keterangan,
            'bulan_terbaik': bulan_terbaik
        })

    # ── Ringkasan ──
    beli    = sum(1 for r in rekomendasi if '🔴' in r['status'])
    tunggu  = sum(1 for r in rekomendasi if '🟢' in r['status'])
    stabil  = sum(1 for r in rekomendasi if '🟡' in r['status'])

    col1, col2, col3 = st.columns(3)
    col1.markdown(f"""
    <div class="bp-card danger" style="text-align:center; padding:16px !important;">
        <div class="bp-card-value" style="font-size:28px !important;">{beli}</div>
        <div class="bp-card-label" style="font-size:13px !important;">🔴 Beli Sekarang</div>
    </div>
    """, unsafe_allow_html=True)
    col2.markdown(f"""
    <div class="bp-card success" style="text-align:center; padding:16px !important;">
        <div class="bp-card-value" style="font-size:28px !important;">{tunggu}</div>
        <div class="bp-card-label" style="font-size:13px !important;">🟢 Tunggu</div>
    </div>
    """, unsafe_allow_html=True)
    col3.markdown(f"""
    <div class="bp-card warning" style="text-align:center; padding:16px !important;">
        <div class="bp-card-value" style="font-size:28px !important;">{stabil}</div>
        <div class="bp-card-label" style="font-size:13px !important;">🟡 Stabil</div>
    </div>
    """, unsafe_allow_html=True)


    st.divider()

    # ── Tabel ──
    df_rek = pd.DataFrame([{
        'Material'     : r['kom'],
        'Tren'         : f"{r['pct']:+.1f}%",
        'Status'       : r['status'],
        'Keterangan'   : r['keterangan'],
        'Waktu Terbaik': r['bulan_terbaik'],
    } for r in rekomendasi])
    st.dataframe(df_rek, use_container_width=True, hide_index=True)

    st.divider()
    with st.expander('ℹ️ Cara membaca rekomendasi ini'):
        st.markdown('''
        | Status | Artinya |
        |---|---|
        | 🔴 Beli Sekarang | Harga diprediksi naik >1% dalam 6 bulan ke depan — sebaiknya beli lebih awal |
        | 🟢 Tunggu | Harga diprediksi turun >1% — tunggu sampai harga mencapai titik terendah |
        | 🟡 Stabil | Perubahan harga <1% — tidak ada urgensi, beli sesuai kebutuhan |

        > ⚠️ Rekomendasi ini bersifat indikatif berdasarkan model prediksi ARIMA.
        > Keputusan pembelian tetap perlu mempertimbangkan kondisi pasar aktual.
        ''')