import pandas as pd  
import numpy as np  
import pickle as pkl  
import streamlit as st  
from PIL import Image as img


# Set page configuration
st.set_page_config(page_title="Financing Prediction", layout="wide")
st.title("Financing Prediction Classifier using Machine Learning")
st.subheader("Fill in the details below to predict the financing category")
st.divider()

# loading in the model to predict on the data  
pickle_in1 = open('rfclassifier.pkl', 'rb')  
classifier1 = pkl.load(pickle_in1)

def prediction1(sektor_ekonomi, pby_bank, kode_produk, jangka_waktu_bulan, nilai_agunan, golongan_pemilik, kategori_usaha, uang_muka, kategori_nasabah, kategori_produk, kategori_segmen, kode_bisnis, jenis_piutang, kategori_portofolio, omset_xbrl, ratio_rbh, equivalen_rate_kontrak):
    prediction1 = classifier1.predict(
    [[sektor_ekonomi, pby_bank, kode_produk, jangka_waktu_bulan, nilai_agunan, golongan_pemilik, kategori_usaha, uang_muka, kategori_nasabah, kategori_produk, kategori_segmen, kode_bisnis, jenis_piutang, kategori_portofolio, omset_xbrl, ratio_rbh, equivalen_rate_kontrak]])  
    print(prediction1)  
    return prediction1


#getting input from user
pby_bank = st.number_input('Financing Amount')
uang_muka = st.number_input('Front Payment Amount')
omset_xbrl = st.number_input('Company Revenue')
ratio_rbh = st.number_input('Profit Sharing Ratio')
jangka_waktu_bulan = st.number_input('Financing Terms - in month')
nilai_agunan = st.number_input('Collateral Value')
equivalen_rate_kontrak = st.number_input('Equivalent Rate Contract')
#getting input for categorical values
sektor_ekonomi = st.selectbox('Economy Sector', ('851000', '649900', '661009', '14600', '410190', '620200', '410149', '610009', '472009', '466990', '960009', '471100', '853000', '106300', '465000', '360000', '649100', '854000', '870000', '14110', '472001', '869000', '464190', '352000',
                                                '453000', '421102', '454001', '852000', '478400', '475900', '478200', '522000', '181000', '201200', '451000', '478300', '410114', '107100', '862000', '639900', '320000', '4190', '475200', '263000', '422190', '11200', '422139', '466309',
                                                '351001', '681107', '432000', '410130', '561009', '501100', '466200', '861000', '466920', '471900', '494300', '561001', '107900', '477200', '681102', '31119', '722000', '210000', '478920', '463309', '141000', '610001', '429190', '473000',
                                                '780000', '463141', '771000', '463209', '421101', '466930', '681105', '462060', '681108', '681109', '521000'))
sektor_ekonomi = int(sektor_ekonomi)
#kode bisnis
kode_bisnis = st.selectbox('Business Code', ('101', '102', '106', '110', '112', '113', '118', '126', '128', '129'))
kode_bisnis = int(kode_bisnis)
#golongan pemilik
golongan_pemilik = st.selectbox('Owner Category', ('601','4140','4513','4599','5599','7130','7140','7173', '7172','7174', '7190','8115', '8139','8152', '8159','9000', ))
golongan_pemilik = int(golongan_pemilik)
#kode Produk
kode_produk = st.selectbox('Product Type', ('902', '903', '904', '905', '911', '913', '916'))
kode_produk =int(kode_produk)
#kategori usaha
kategori_usaha = st.selectbox('Business Category', ('10', '20', '30', '40', '50', '60', '70', '80', '90', '99'))
kategori_usaha = int(kategori_usaha)
#kategori nasabah
kategori_nasabah = st.selectbox('Customer Category', ('Yayasan', 'Koperasi', 'Perorangan Produktif', 'Kontraktor', 'Perusahaan', 'BMT (Baitul Maal Wattamwil)', 'BPRS (Bank Pembiayaan Rakyat Syariah)', 'Developer'))
if kategori_nasabah == 'Yayasan':
    kategori_nasabah = 0
elif kategori_nasabah == 'Koperasi':
    kategori_nasabah = 1
elif kategori_nasabah == 'Perorangan Produktif':
    kategori_nasabah = 2
elif kategori_nasabah == 'Kontraktor':
    kategori_nasabah = 3
elif kategori_nasabah == 'Perusahaan':
    kategori_nasabah = 4
elif kategori_nasabah == 'BMT (Baitul Maal Wattamwil)':
    kategori_nasabah = 5
elif kategori_nasabah == 'BPRS (Bank Pembiayaan Rakyat Syariah)':
    kategori_nasabah = 6
elif kategori_nasabah == 'Developer':
    kategori_nasabah = 7
#kategori produk
kategori_produk = st.selectbox('Product Category', ('Investasi', 'Modal Kerja'))
if kategori_produk == 'Investasi':
    kategori_produk = 0
elif kategori_produk == 'Modal Kerja':
    kategori_produk = 1
#kategori segmen
kategori_segmen = st.selectbox('Segment Category', ('1', '2', '3', '4', '5', '9', '11'))
kategori_segmen = int(kategori_segmen)
#jenis piutang
jenis_piutang = st.selectbox('Receivables Type', ('P01', 'P03','P99'))
if jenis_piutang == 'P01':
    jenis_piutang = 0
elif jenis_piutang == 'P03':
    jenis_piutang = 1
elif jenis_piutang == 'P99':
    jenis_piutang = 2
#kategori portofolio
kategori_portofolio = st.selectbox('Portfolio Category', ('15', '16', '35', '36', '39','42', '52', '70'))
kategori_portofolio = int(kategori_portofolio)
result = ''

if st.button ("Predict"):
    result = prediction1 (sektor_ekonomi, pby_bank, kode_produk, jangka_waktu_bulan, nilai_agunan, golongan_pemilik, kategori_usaha, uang_muka, kategori_nasabah, kategori_produk, kategori_segmen, kode_bisnis, jenis_piutang, kategori_portofolio, omset_xbrl, ratio_rbh, equivalen_rate_kontrak)
    if result[0] == 1:
        st.success ('The customer above can be given facility in between 500 million - 2 billion rupiah')
    if result[0] == 2:
        st.success ('The customer above can be given facility in between 2 billion - 5 billion rupiah')
    if result[0] == 3:
        st.success ('The customer above can be given facility in between 5 billion - 10 billion rupiah')
    if result[0] == 4:
        st.success ('The customer above can be given facility in between 10 billion - 30 billion or more (on special case) rupiah')
