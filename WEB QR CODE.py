import streamlit as st
import base64
import os

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Zon Budaya Penang | Metaverse", layout="wide")

# Folder utama untuk imej
FOLDER_GAMBAR = "GAMBAR"

# --- 2. DATA TEMPAT MENARIK (DISINKRONKAN 100% DENGAN DOKUMEN WORD) ---
DATA_TEMPAT = {
    "Fort Cornwallis": {
        "sejarah": "• Ia berfungsi sebagai benteng pertahanan, terutamanya disebabkan kedudukan Pulau Pinang yang strategik di pintu masuk Selat Melaka.\n• Kota ini dibangunkan oleh Francis Light, hanya selepas 14 hari kedatangannya ke pulau tersebut.\n• Nama kota ini diambil sempena Charles Earl Cornwallis II, yang merupakan Gabenor Jeneral Inggeris di India pada waktu itu.",
        "binaan": "• Dibina daripada kayu dan batang nibung dengan keluasan 46.4 meter persegi.\n• Dinaik taraf pada tahun 1808 dan digantikan dengan binaan batu.\n• Pembinaan menggunakan tenaga kerja dari orang buangan dari India.",
        "tahun": "• 1786\n• Dinaik taraf pada 1808",
        "lokasi": "• Georgetown, Pulau Pinang",
        "budaya": "• Pengaruh budaya British melalui pembinaan kota oleh Francis Light.\n• Pengaruh budaya India melalui penggunaan tenaga buruh dari India.\n• Hubungan budaya serantau antara kuasa penjajah dan kerajaan Melayu.\n• Kewujudan meriam hadiah dan rampasan sebagai simbol interaksi sejarah dan budaya.",
        "kegunaan": "• Diwartakan di bawah Akta Benda Purba.\n• Pusat kegiatan seni dan kebudayaan.\n• Warisan sejarah dan pelancongan.\n• Daya tarikan pelancong utama.",
        "fail_asal": "Fort Cornwallis",
        "maps": "https://maps.google.com/?q=Fort+Cornwallis"
    },
    "Penang Town Hall": {
        "sejarah": "• Merupakan bangunan perbandaran tertua di Pulau Pinang.\n• Diakui sebagai bangunan Gred 1 oleh Muzium Negara di bawah Akta Benda Purba 1976.\n• Dirasmikan oleh Sir Frederick Weld, yang merupakan Gabenor Negeri-negeri Selat pada tahun 1880.",
        "binaan": "• Mempunyai reka bentuk kolonial yang gah dan klasik.\n• Pernah digunakan sebagai set penggambaran filem antarabangsa seperti 'Anna and the King'.",
        "tahun": "• 1880 (Asal)\n• 1890 (Pembesaran)",
        "lokasi": "• Georgetown, Pulau Pinang",
        "budaya": "• Pusat aktiviti sosial bagi golongan elit Eropah pada zaman dahulu.\n• Dipanggil oleh masyarakat Hokkien sebagai 'Ang Mo Kuan' (Bangunan Orang Putih).\n• Mencerminkan pengaruh pentadbiran British di Pulau Pinang.",
        "kegunaan": "• Pejabat pentadbiran kerajaan.\n• Tapak warisan sejarah dunia UNESCO.",
        "fail_asal": "Penang Town Hall",
        "maps": "https://maps.google.com/?q=Penang+Town+Hall"
    },
    "St. George's Church": {
        "sejarah": "• Gereja Anglikan tertua di Asia Tenggara.\n• Dibina di bawah naungan Syarikat Hindia Timur Inggeris (EIC).\n• Dibina oleh Robert Smith dengan menggunakan tenaga buruh dari India.",
        "binaan": "• Menggunakan gaya seni bina Georgian Palladian.\n• Mempunyai tiang-tiang stuko yang besar, lantai marmar, dan pintu berbilah kayu.\n• Mempunyai peringatan Francis Light di hadapan gereja.",
        "tahun": "• 1817 - 1818\n• Era Kolonial British",
        "lokasi": "• Lebuh Farquhar, Georgetown",
        "budaya": "• Gabungan unsur budaya Eropah (Gereja Anglikan) dengan sejarah kolonial di rantau ini.\n• Simbol kehadiran masyarakat Kristian awal di Pulau Pinang.",
        "kegunaan": "• Pusat aktiviti keagamaan bagi penganut Kristian.\n• Tapak warisan sejarah dunia UNESCO (Kemasukan percuma).",
        "fail_asal": "St. George's Church",
        "maps": "https://maps.google.com/?q=St+Georges+Church+Penang"
    },
    "Armenian Street": {
        "sejarah": "• Dahulu dikenali sebagai 'Malay Lane'.\n• Nama jalan ini diambil sempena kehadiran komuniti pedagang Armenia di kawasan tersebut.\n• Pernah menjadi lokasi aktiviti revolusi Sun Yat-sen pada tahun 1910.",
        "binaan": "• Kawasan ini dipenuhi dengan rumah-rumah kedai warisan dua tingkat yang dibina pada abad ke-19.\n• Kini dihiasi dengan mural jalanan moden.",
        "tahun": "• Abad ke-19\n• Status Warisan Dunia UNESCO (2008)",
        "lokasi": "• Lebuh Armenian, Georgetown",
        "budaya": "• Integrasi budaya antara komuniti Melayu, Armenia dan Cina.\n• Terkenal dengan mural 'Kids on Bicycle' dan lorong payung yang melambangkan seni jalanan moden.",
        "kegunaan": "• Hab seni kreatif, muzium warisan, dan kawasan pejalan kaki yang sangat popular.",
        "fail_asal": "Armenian Street",
        "maps": "https://maps.google.com/?q=Armenian+Street+Penang"
    },
    "Cheong Fatt Tze Mansion": {
        "sejarah": "• Dikenali sebagai 'Blue Mansion'.\n• Pernah dimiliki oleh jutawan dan usahawan Cheong Fatt Tze.\n• Beliau mahu mengekalkan akar budaya Cina di tengah-tengah pengaruh Barat.",
        "binaan": "• Rumah halaman yang dibina mengikut gaya seni bina Su-Chow.\n• Menggunakan hiasan kaca dari Scotland dan jubin lantai dari Eropah.",
        "tahun": "• Akhir Abad ke-19\n• Dipulihkan sepenuhnya pada tahun 1990-an",
        "lokasi": "• Lebuh Leith, Georgetown",
        "budaya": "• Mematuhi prinsip Feng Shui yang ketat.\n• Warna biru indigo ikonik yang dihasilkan daripada tumbuhan tempatan (nila).",
        "kegunaan": "• Hotel butik mewah, muzium warisan, dan lokasi penggambaran filem.",
        "fail_asal": "Cheong Fatt Tze Mansion",
        "maps": "https://maps.google.com/?q=Cheong+Fatt+Tze+Mansion"
    },
    "Pinang Peranakan Mansion": {
        "sejarah": "• Dahulu dikenali sebagai 'Hai Kee Chan' (Rumah Gedung Laut).\n• Merupakan bekas kediaman dan pejabat Kapitan Cina Chung Keng Kwee.",
        "binaan": "• Seni bina eklektik yang menggabungkan ukiran kayu Cina, jubin lantai Inggeris dan besi tempala dari Scotland.\n• Dipenuhi dengan koleksi porselin Ming dan perabot antik.",
        "tahun": "• Lewat 1820-an hingga 1920-an\n• Era kegemilangan masyarakat Peranakan",
        "lokasi": "• Lebuh Gereja, Georgetown",
        "budaya": "• Melambangkan gaya hidup mewah golongan Baba Nyonya.\n• Mempamerkan warisan masakan Nyonya dan busana tradisional (kebaya).",
        "kegunaan": "• Muzium gaya hidup masyarakat Peranakan.\n• Lokasi sewaan bagi majlis perkahwinan tradisional dan penggambaran drama.",
        "fail_asal": "Pinang Peranakan Mansion",
        "maps": "https://maps.google.com/?q=Pinang+Peranakan+Mansion"
    },
    "Clan Jetties of Penang": {
        "sejarah": "• Merupakan perkampungan air tradisional yang dihuni oleh pendatang dari China yang bekerja sebagai buruh di pelabuhan.\n• Dibina untuk mengelakkan pembayaran cukai di darat pada zaman dahulu.",
        "binaan": "• Terdiri daripada rumah-rumah dan jambatan kayu yang dibina di atas cerucuk kayu di pesisiran pantai.",
        "tahun": "• Bermula sekitar 1882\n• Abad ke-19",
        "lokasi": "• Pengkalan Weld, Georgetown",
        "budaya": "• Setiap jeti dinamakan mengikut klan keluarga tertentu (Chew, Lim, Tan, Yeoh).\n• Mengekalkan tradisi kehidupan bermasyarakat di atas air.",
        "kegunaan": "• Kawasan petempatan kediaman.\n• Kawasan tarikan pelancong dan tapak warisan UNESCO.",
        "fail_asal": "Clan Jetties of Penang",
        "maps": "https://maps.google.com/?q=Clan+Jetties+Penang"
    },
    "Leong San Tong Khoo Kongsi": {
        "sejarah": "• Merupakan rumah kongsi klan terbesar di Malaysia.\n• Melambangkan kekayaan dan perpaduan klan Khoo pada masa dahulu.",
        "binaan": "• Mempunyai ukiran batu dan kayu yang sangat halus dan terperinci.\n• Bumbung gaya Fujian (Hokkien) yang dihiasi dengan seramik warna-warni.",
        "tahun": "• Akhir Abad ke-19 (Asal)\n• Awal Abad ke-20 (Dibina semula selepas kebakaran)",
        "lokasi": "• Cannon Square, Georgetown",
        "budaya": "• Pusat aktiviti memuja leluhur (nenek moyang).\n• Menjadi tempat persembahan opera Cina semasa perayaan tertentu.",
        "kegunaan": "• Pusat aktiviti klan Khoo.\n• Tapak warisan sejarah dunia UNESCO dan destinasi pelancongan.",
        "fail_asal": "Leong San Tong Khoo Kongsi",
        "maps": "https://maps.google.com/?q=Khoo+Kongsi"
    },
    "Penang State Museum": {
        "sejarah": "• Ditubuhkan untuk mendokumentasikan sejarah perkembangan negeri Pulau Pinang daripada sebuah pusat perdagangan kepada sebuah bandar raya moden.",
        "binaan": "• Bangunan ini asalnya merupakan bangunan Penang Free School yang pertama (1816).\n• Mempunyai seni bina kolonial yang klasik.",
        "tahun": "• Bangunan dibina pada 1816\n• Dibuka sebagai muzium pada 1964",
        "lokasi": "• Lebuh Farquhar, Georgetown",
        "budaya": "• Mempamerkan kepelbagaian etnik melalui koleksi pakaian, peralatan harian dan seni bina masyarakat setempat.",
        "kegunaan": "• Muzium rasmi negeri Pulau Pinang.\n• Galeri seni visual dan pusat rujukan sejarah negeri.",
        "fail_asal": "Penang State Museum",
        "maps": "https://maps.google.com/?q=Penang+State+Museum"
    },
    "Kapitan Keling Mosque": {
        "sejarah": "• Diasaskan oleh Cauder Mohudeen, seorang ketua masyarakat (Kapitan) bagi komuniti India Muslim pada tahun 1801.\n• Merupakan masjid tertua dan terbesar di Georgetown.",
        "binaan": "• Seni bina yang menggabungkan elemen Mughal (India) dan kolonial British.\n• Mempunyai kubah besar berwarna hitam dan minaret (menara) yang tinggi.",
        "tahun": "• 1801\n• Era Kolonial British",
        "lokasi": "• Lebuh Buckingham, Georgetown",
        "budaya": "• Melambangkan warisan dan sejarah masyarakat India Muslim di Pulau Pinang.\n• Menjadi simbol keharmonian beragama di kawasan 'Street of Harmony'.",
        "kegunaan": "• Tempat ibadah harian bagi umat Islam.\n• Tapak pelancongan warisan sejarah.",
        "fail_asal": "Kapitan Keling Mosque",
        "maps": "https://maps.google.com/?q=Kapitan+Keling+Mosque"
    },
    "Snake Temple": {
        "sejarah": "• Dibina sebagai tanda penghormatan kepada sami Chor Soo Kong yang dipercayai mempunyai kuasa luar biasa melindungi haiwan.",
        "binaan": "• Sebuah tokong tradisional Cina yang unik kerana terdapat banyak ular jenis 'Wagler’s Pit Viper' yang hidup di dalamnya.",
        "tahun": "• 1850\n• Abad ke-19",
        "lokasi": "• Bayan Lepas, Pulau Pinang",
        "budaya": "• Lagenda menceritakan ular-ular ini datang sendiri ke tokong selepas pembinaannya sebagai tempat berlindung.\n• Tradisi kepercayaan penganut Tao terhadap kesucian sami tersebut.",
        "kegunaan": "• Tempat ibadah bagi penganut Buddha/Tao.\n• Tarikan pelancongan yang sangat unik.",
        "fail_asal": "Snake Temple",
        "maps": "https://maps.google.com/?q=Snake+Temple+Penang"
    },
    "Wat Chaiyamangalaram": {
        "sejarah": "• Merupakan sebuah tokong Siam yang terkenal kerana menempatkan patung Buddha Berbaring yang ke-3 terbesar di dunia.",
        "binaan": "• Menampilkan seni bina tradisional Thai yang berwarna-warni.\n• Pintu masuk dihiasi dengan patung Naga dan penjaga gergasi yang garang.",
        "tahun": "• 1845\n• Abad ke-19",
        "lokasi": "• Lorong Burma, Georgetown",
        "budaya": "• Pusat sambutan perayaan Songkran (Tahun Baru Thai) dan Loy Krathong.\n• Melambangkan sejarah komuniti Siam di Pulau Pinang.",
        "kegunaan": "• Tempat ibadah bagi masyarakat penganut Buddha Thai.\n• Tarikan budaya dan pelancongan.",
        "fail_asal": "Wat Chaiyamangalaram",
        "maps": "https://maps.google.com/?q=Wat+Chaiyamangalaram"
    },
    "Kek Lok Si Temple": {
        "sejarah": "• Dikenali sebagai 'Kuil Kebahagiaan Agung'.\n• Merupakan kuil Buddha yang terbesar di Asia Tenggara.",
        "binaan": "• Tarikan utamanya ialah Pagoda 7 tingkat (Pagoda Rama VI) yang menggabungkan seni bina Cina (dasar), Thai (tengah) dan Burma (puncak).\n• Patung gangsa Kuan Yin yang sangat tinggi.",
        "tahun": "• 1890 (Mula pembinaan)\n• Siap sepenuhnya pada awal abad ke-20",
        "lokasi": "• Air Itam, Pulau Pinang",
        "budaya": "• Melambangkan perpaduan pelbagai mazhab Buddha (Mahayana dan Theravada).\n• Terkenal dengan festival lampu yang sangat indah semasa Tahun Baru Cina.",
        "kegunaan": "• Pusat meditasi, tempat ibadah dan pelancongan.",
        "fail_asal": "Kek Lok Si Temple",
        "maps": "https://maps.google.com/?q=Kek+Lok+Si+Temple"
    },
    "Rumah P. Ramlee": {
        "sejarah": "• Merupakan rumah kelahiran Seniman Agung Malaysia, Tan Sri P. Ramlee pada 22 Mac 1929.",
        "binaan": "• Rumah kayu tradisional Melayu dengan struktur bertiang tinggi, bumbung atap dan tangga kayu.",
        "tahun": "• 1926 (Dibina asal oleh bapanya)\n• Dipulihkan oleh Arkib Negara pada 1991",
        "lokasi": "• Jalan P. Ramlee, Georgetown",
        "budaya": "• Melambangkan warisan seni muzik dan perfileman Melayu klasik yang dibawa oleh P. Ramlee.\n• Mempamerkan gaya hidup tradisional Melayu di Pulau Pinang.",
        "kegunaan": "• Muzium memorial yang mempamerkan koleksi barangan peribadi P. Ramlee.\n• Pusat rujukan warisan seni negara.",
        "fail_asal": "Rumah P. Ramlee",
        "maps": "https://maps.google.com/?q=Rumah+P+Ramlee"
    },
    "Little India Penang": {
        "sejarah": "• Kawasan ini merupakan penempatan awal bagi pedagang dan pekerja yang datang dari selatan India semasa era penjajahan British.",
        "binaan": "• Terdiri daripada deretan rumah kedai tradisional dua tingkat yang dihiasi dengan warna-warna terang dan papan tanda kedai dalam bahasa Tamil.",
        "tahun": "• Abad ke-19\n• Era Kolonial British",
        "lokasi": "• Lebuh Pasar, Lebuh Chulia & Lebuh Queen, Georgetown",
        "budaya": "• Terkenal dengan muzik Bollywood, aroma rempah ratus, tekstil sari, dan makanan tradisional India.\n• Pusat sambutan Deepavali dan Thaipusam yang meriah.",
        "kegunaan": "• Hub ekonomi bagi komuniti India.\n• Destinasi kulinari dan beli-belah yang popular.",
        "fail_asal": "Little India Penang",
        "maps": "https://maps.google.com/?q=Little+India+Penang"
    },
    "Balik Pulau": {
        "sejarah": "• Kawasan ini asalnya merupakan pusat pertanian bagi Pulau Pinang, terutama bagi tanaman durian, buah pala dan cengkih.",
        "binaan": "• Landskap yang masih mengekalkan kehijauan sawah padi, kebun buah-buahan dan rumah-rumah kampung asli Melayu.",
        "tahun": "• Abad ke-19\n• Era penempatan awal masyarakat petani",
        "lokasi": "• Daerah Barat Daya, Pulau Pinang",
        "budaya": "• Mencerminkan kehidupan harmoni masyarakat kampung Melayu, Cina dan India yang terlibat dalam aktiviti pertanian.\n• Terkenal dengan pesta durian tahunan.",
        "kegunaan": "• Destinasi agro-pelancongan.\n• Pusat pembekalan hasil bumi Pulau Pinang.",
        "fail_asal": "Balik Pulau",
        "maps": "https://maps.google.com/?q=Balik+Pulau"
    },
    "Pulau Betong": {
        "sejarah": "• Sebuah perkampungan nelayan tradisional yang telah lama wujud sebagai pembekal utama hasil laut segar bagi penduduk tempatan.",
        "binaan": "• Jeti kayu nelayan, kawasan mengeringkan ikan dan kedai-kedai menjual hasil laut di sepanjang pesisir pantai.",
        "tahun": "• Abad ke-19\n• Era penempatan masyarakat nelayan",
        "lokasi": "• Balik Pulau (Barat Daya Pulau Pinang)",
        "budaya": "• Menampilkan cara hidup masyarakat nelayan yang sederhana.\n• Terkenal dengan jualan 'ikan segar dari bot' yang menjadi tradisi penduduk tempatan.",
        "kegunaan": "• Pusat bekalan ikan segar.\n• Tarikan makanan laut (seafood) dan pelancongan alam semula jadi.",
        "fail_asal": "Pulau Betong",
        "maps": "https://maps.google.com/?q=Pulau+Betong"
    },
    "Bukit Bendera": {
        "sejarah": "• Merupakan stesen tanah tinggi yang tertua di Malaysia.\n• Dahulu digunakan oleh pegawai British sebagai tempat berehat daripada cuaca panas di bandar.",
        "binaan": "• Tarikan utama ialah kereta api funikular yang mendaki lereng curam.\n• Banglo-banglo bersejarah gaya kolonial Eropah.",
        "tahun": "• 1788 (Ditemui oleh Francis Light)\n• 1923 (Kereta api funikular mula beroperasi)",
        "lokasi": "• Air Itam, Pulau Pinang",
        "budaya": "• Gabungan warisan sejarah kolonial dengan keindahan flora dan fauna tropika.\n• Diiktiraf sebagai Rizab Biosfera UNESCO.",
        "kegunaan": "• Pusat rekreasi dan pelancongan utama.\n• Kawasan pemuliharaan alam semula jadi.",
        "fail_asal": "Bukit Bendera",
        "maps": "https://maps.google.com/?q=Penang+Hill"
    },
    "Tropical Spice Garden": {
        "sejarah": "• Merupakan taman rempah pertama di Asia Tenggara yang dibina di atas bekas tapak ladang getah yang terbiar.",
        "binaan": "• Mempunyai landskap hutan tropika yang indah dengan lebih 500 spesies tumbuhan rempah dan herba eksotik.",
        "tahun": "• Dibuka pada 2003\n• Era Pelancongan Moden",
        "lokasi": "• Teluk Bahang, Pulau Pinang",
        "budaya": "• Memberikan pendidikan tentang kepentingan rempah ratus dalam sejarah perdagangan dunia dan perubatan tradisional.",
        "kegunaan": "• Pusat ekopelancongan dan pendidikan botani.\n• Tempat bagi kelas memasak tradisional.",
        "fail_asal": "Tropical Spice Garden",
        "maps": "https://maps.google.com/?q=Tropical+Spice+Garden"
    },
    "Batu Ferringhi": {
        "sejarah": "• Asalnya merupakan perkampungan nelayan yang kecil sebelum berkembang menjadi destinasi pantai yang terkenal di dunia.",
        "binaan": "• Kawasan persisiran pantai yang panjang dengan pasir halus, dikelilingi oleh hotel-hotel bertaraf antarabangsa.",
        "tahun": "• Abad ke-19 (Sebagai penempatan awal)\n• Berkembang pesat sejak 1970-an",
        "lokasi": "• Pantai Utara, Pulau Pinang",
        "budaya": "• Terkenal dengan aktiviti pasar malam (Night Market) yang menjual pelbagai barangan kraf dan cenderamata.\n• Budaya sukan air dan riadah pantai.",
        "kegunaan": "• Hub perhotelan dan pelancongan antarabangsa.\n• Kawasan riadah pantai bagi keluarga.",
        "fail_asal": "Batu Ferringhi",
        "maps": "https://maps.google.com/?q=Batu+Ferringhi"
    },
    "Penang War Museum": {
        "sejarah": "• Merupakan bekas kubu pertahanan British yang dibina untuk melindungi pulau daripada serangan laut.\n• Jatuh ke tangan Jepun pada Disember 1941 semasa Perang Dunia Kedua.",
        "binaan": "• Terdiri daripada terowong bawah tanah, berek tentera, bilik penyeksaan dan menara pemerhati yang masih dikekalkan.",
        "tahun": "• 1930-an (Dibina oleh British)\n• Dibuka sebagai muzium pada 2002",
        "lokasi": "• Batu Maung, Pulau Pinang",
        "budaya": "• Menyimpan sejarah ketenteraan yang kelam dan tragis semasa era peperangan.\n• Memperingati pengorbanan askar-askar dalam mempertahankan kedaulatan.",
        "kegunaan": "• Muzium sejarah peperangan.\n• Destinasi 'dark tourism' yang popular.",
        "fail_asal": "Penang War Museum",
        "maps": "https://maps.google.com/?q=Penang+War+Museum"
    },
    "Hameediyah Restaurant": {
        "sejarah": "• Merupakan restoran Nasi Kandar yang tertua di Malaysia, bermula sejak tahun 1907.\n• Perniagaan ini dimulakan oleh pendatang dari India Muslim yang menjual nasi di bawah pokok.",
        "binaan": "• Terletak dalam bangunan rumah kedai tradisional dua tingkat di tengah bandar Georgetown yang mengekalkan hiasan dalaman klasik.",
        "tahun": "• 1907 (Mula beroperasi)\n• Abad ke-20",
        "lokasi": "• Lebuh Campbell, Georgetown",
        "budaya": "• Melambangkan tradisi masakan India Muslim (Mamak) yang diwarisi turun-temurun.\n• Menjadi simbol budaya kulinari Nasi Kandar di Pulau Pinang.",
        "kegunaan": "• Restoran ikonik bagi penduduk tempatan dan pelancong.\n• Tarikan gastronomi utama negeri.",
        "fail_asal": "Hameediyah Restaurant",
        "maps": "https://maps.google.com/?q=Hameediyah+Restaurant"
    },
    "Asam Laksa": {
        "sejarah": "• Merupakan hidangan mi kuah ikan yang masam dan pedas.\n• Merupakan warisan kulinari gabungan budaya masyarakat Melayu pesisir pantai dan masyarakat Peranakan.",
        "binaan": "• Diperbuat daripada mi beras tebal, diletakkan dalam kuah ikan kembung bersama bunga kantan, nenas, timun dan daun kesum.",
        "tahun": "• Warisan Tradisional\n• Berkembang sejak zaman dahulu di perkampungan nelayan",
        "lokasi": "• Sangat popular di gerai-gerai sekitar Air Itam, Pulau Pinang.",
        "budaya": "• Mencerminkan budaya makanan yang menggunakan hasil laut dan ulam-ulaman segar tempatan.\n• Menjadi simbol gastronomi terkenal Malaysia di peringkat antarabangsa.",
        "kegunaan": "• Dijual di gerai jalanan, kedai kopi dan restoran tempatan.\n• Dihidangkan dalam acara keluarga dan budaya masyarakat setempat.",
        "fail_asal": "Asam Laksa",
        "maps": "https://maps.google.com/?q=Asam+Laksa+Penang"
    },
    "Char Kuetiau": {
        "sejarah": "• Berasal daripada masyarakat Teochew dari Chaoshan, China.\n• Berkembang di Pulau Pinang semasa zaman kolonial British.\n• Pada awalnya dimasak oleh nelayan dan buruh Cina menggunakan bahan laut tempatan.\n• Menjadi makanan jalanan ikonik Pulau Pinang dan Malaysia.",
        "binaan": "• Menggunakan mi kuetiau leper sebagai bahan utama.\n• Dimasak bersama udang, kerang, tauge, telur, kucai dan kicap.\n• Memerlukan teknik memasak 'wok hei' untuk menghasilkan rasa dan aroma khas.\n• Terdapat variasi moden menggunakan udang besar, sotong dan telur itik.",
        "tahun": "• Bermula sejak zaman penghijrahan masyarakat Teochew ke Tanah Melayu.\n• Berkembang semasa era kolonial British di Pulau Pinang.\n• Kini menjadi makanan warisan terkenal Malaysia.",
        "lokasi": "• Popular di sekitar George Town dan seluruh Pulau Pinang, Malaysia.",
        "budaya": "• Menggabungkan budaya makanan Teochew dan masyarakat Cina Pulau Pinang.\n• Mencerminkan budaya masyarakat nelayan dan buruh Cina.\n• Menjadi simbol warisan makanan jalanan Pulau Pinang.\n• Menonjolkan tradisi memasak menggunakan teknik 'wok hei'.",
        "kegunaan": "• Dijual di gerai jalanan, medan selera dan restoran.\n• Menjadi tarikan pelancongan makanan di Pulau Pinang.\n• Dihidangkan sebagai makanan harian masyarakat tempatan.\n• Diiktiraf sebagai antara makanan ikonik Malaysia.",
        "fail_asal": "Char Kuetiau",
        "maps": "https://maps.google.com/?q=Char+Koay+Teow+Penang"
    }
}

# --- 3. FUNGSI PEMBANTU ---
def cari_imej(nama_fail_tanpa_ext):
    extensions = ['.jpeg', '.jpg', '.JPG', '.png']
    for folder in ["", FOLDER_GAMBAR]:
        for ext in extensions:
            path = os.path.join(folder, nama_fail_tanpa_ext + ext)
            if os.path.exists(path):
                return path
    return None

@st.cache_resource
def get_base64_image(image_path):
    if image_path and os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode()
            ext = image_path.split('.')[-1].lower()
            return f"data:image/{ext};base64,{encoded}"
    return ""

# --- 4. CSS TEMA METAVERSE ---
hero_bg_path = cari_imej('BACKGROUND HERO SECTION (2)')
hero_bg_base64 = get_base64_image(hero_bg_path)

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;700&family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;600;700&display=swap');
    
    .stApp {{
        background-color: #05070a;
        background-image: radial-gradient(rgba(0, 242, 255, 0.08) 1.5px, transparent 1.5px);
        background-size: 50px 50px;
        font-family: 'Poppins', sans-serif;
    }}

    .hero-box {{
        position: relative;
        height: 420px;
        border-radius: 25px;
        background-image: linear-gradient(to bottom, rgba(0,0,0,0.3), rgba(5,7,10,0.9)), url("{hero_bg_base64}");
        background-size: cover;
        background-position: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        border: 2px solid rgba(0, 242, 255, 0.4);
        box-shadow: 0 0 50px rgba(0, 242, 255, 0.15);
        margin-bottom: 40px;
        overflow: hidden;
    }}

    .hero-title {{
        color: #ffffff;
        font-family: 'Orbitron', sans-serif;
        font-size: clamp(1.8rem, 5vw, 3.8rem);
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 4px;
        text-shadow: 0 0 25px rgba(0, 242, 255, 0.8);
        margin: 0;
        text-align: center;
        padding: 0 20px;
    }}

    .hero-subtitle {{
        color: #00f2ff;
        font-family: 'Rajdhani', sans-serif;
        font-size: clamp(1rem, 2vw, 1.6rem);
        font-weight: 700;
        letter-spacing: 6px;
        text-transform: uppercase;
        margin-top: 10px;
        opacity: 0.9;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }}

    .intro-card {{
        background: rgba(10, 20, 30, 0.6);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(0, 242, 255, 0.2);
        border-radius: 20px;
        padding: 35px;
        margin-bottom: 50px;
        box-shadow: inset 0 0 20px rgba(0, 242, 255, 0.05);
    }}

    .intro-text {{
        color: #e0e0e0;
        font-family: 'Poppins', sans-serif;
        font-size: 1.15rem;
        line-height: 1.8;
        text-align: justify;
        max-width: 1000px;
        margin: 0 auto;
    }}

    .intro-highlight {{
        color: #00f2ff;
        font-weight: 700;
        text-shadow: 0 0 10px rgba(0, 242, 255, 0.3);
    }}

    .intro-divider {{
        height: 2px;
        background: linear-gradient(90deg, transparent, #00f2ff, transparent);
        width: 60%;
        margin: 25px auto;
        opacity: 0.4;
    }}

    .glass-card {{
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 15px;
        transition: all 0.4s ease;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }}

    .glass-card:hover {{
        transform: translateY(-12px);
        background: rgba(0, 242, 255, 0.08);
        border: 1px solid #00f2ff;
        box-shadow: 0 0 30px rgba(0, 242, 255, 0.3);
    }}

    .img-frame {{
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.1);
    }}

    .place-text {{ 
        font-weight: 700; color: #00f2ff; 
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase; letter-spacing: 1.2px;
        font-size: 0.9rem; margin: 15px 0;
    }}

    @keyframes pageIn {{
        0% {{ opacity: 0; transform: translateY(30px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}

    .detail-wrapper {{
        animation: pageIn 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .detail-box {{ 
        background: rgba(5, 10, 15, 0.9);
        padding: 40px; border-radius: 30px; 
        border: 1px solid rgba(0, 242, 255, 0.3);
        box-shadow: 0 0 60px rgba(0, 242, 255, 0.1);
    }}

    .data-title {{
        color: #00f2ff; font-family: 'Orbitron', sans-serif; font-size: 1.3rem;
        margin-top: 35px; border-left: 4px solid #ff00ff; padding-left: 15px;
        text-transform: uppercase; letter-spacing: 2px;
    }}
    
    .point-text {{
        padding: 15px 0; color: #d0d0d0; font-size: 1.1rem; font-family: 'Rajdhani', sans-serif;
        font-weight: 500; line-height: 1.5;
        white-space: pre-line;
    }}

    div.stButton > button {{
        background: transparent !important;
        border: 1px solid #00f2ff !important;
        color: #00f2ff !important;
        font-family: 'Orbitron', sans-serif !important;
        border-radius: 10px !important;
        transition: 0.4s !important;
    }}
    
    div.stButton > button:hover {{
        background: #00f2ff !important;
        color: #000 !important;
        box-shadow: 0 0 20px #00f2ff;
    }}

    .gps-nav-btn {{
        display: block; width: 100%; background: linear-gradient(90deg, #7000ff, #00f2ff);
        color: white !important; padding: 18px; border-radius: 15px;
        font-family: 'Orbitron', sans-serif; text-decoration: none; text-align: center;
        font-size: 1.2rem; font-weight: 700; margin-top: 30px;
    }}
</style>
""", unsafe_allow_html=True)

# --- 5. KOMPONEN UI ---
def place_card_clickable(name):
    path_fail = cari_imej(DATA_TEMPAT[name]['fail_asal'])
    img_b64 = get_base64_image(path_fail)
    
    st.markdown(f"""
    <div class="glass-card">
        <div class="place-text">{name}</div>
        <img src="{img_b64}" class="img-frame">
    """, unsafe_allow_html=True)
    
    if st.button(f"🏛️ Teroka Warisan", key=f"btn_{name}", use_container_width=True):
        st.query_params["place"] = name
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

def paparkan_halaman_detail(nama):
    data = DATA_TEMPAT.get(nama)
    st.markdown('<div class="detail-wrapper">', unsafe_allow_html=True)
    
    if st.button("⬅️ KEMBALI KE HUB UTAMA"):
        st.query_params.clear()
        st.rerun()
    
    if data:
        st.markdown(f"<h1 style='color:#00f2ff; text-align:center; font-size:3.2rem; font-family:Orbitron; margin: 30px 0;'>{nama}</h1>", unsafe_allow_html=True)
        
        path_fail = cari_imej(data['fail_asal'])
        
        col1, col2, col3 = st.columns([1.5, 2, 1.5])
        with col2:
            st.image(path_fail, width=450)
            
        st.markdown("<div class='detail-box'>", unsafe_allow_html=True)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"<div class='data-title'>📜 SEJARAH</div><div class='point-text'>{data['sejarah']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='data-title'>🗓️ TAHUN / ERA</div><div class='point-text'>{data['tahun']}</div>", unsafe_allow_html=True)
        with c2:
            st.markdown(f"<div class='data-title'>🏛️ BINAAN / CIRI</div><div class='point-text'>{data['binaan']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='data-title'>🎭 KEBUDAYAAN</div><div class='point-text'>{data['budaya']}</div>", unsafe_allow_html=True)
        with c3:
            st.markdown(f"<div class='data-title'>📍 LOKASI</div><div class='point-text'>{data['lokasi']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='data-title'>🎟️ KEGUNAAN KINI</div><div class='point-text'>{data['kegunaan']}</div>", unsafe_allow_html=True)
        
        st.markdown(f'<a href="{data["maps"]}" target="_blank" class="gps-nav-btn">📍 HUBUNGKAN KOORDINAT GPS</a>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- 6. LOGIK UTAMA ---
qp = st.query_params
if "place" in qp:
    paparkan_halaman_detail(qp["place"])
else:
    st.markdown(f"""
    <div class="hero-box">
        <h1 class="hero-title">ZON BUDAYA PULAU PINANG</h1>
        <div class="hero-subtitle">Where Heritage Meets the Future</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="intro-card">
        <div class="intro-text">
            Pulau Pinang, yang asalnya merupakan sebahagian daripada Kesultanan Kedah, menyimpan sejarah yang jauh lebih lama daripada apa yang dicatatkan pada zaman kolonial. Sebelum ia dikenali dengan nama yang ada sekarang, pulau ini dipanggil <span class="intro-highlight">Pulau Ka Satu</span> oleh seorang pelayar bernama Ragam, sementara penduduk setempat lebih mengenali kawasan Georgetown hari ini sebagai <span class="intro-highlight">Tanjong Penaga</span>.
            <br><br>
            Walaupun sering dikaitkan dengan kedatangan British pada tahun 1786, sebenarnya bukti arkeologi menunjukkan bahawa Pulau Pinang dan Seberang Perai telah dihuni manusia sejak zaman Neolitik, dengan penemuan alat batu berusia sekitar 5,000 tahun. Bahkan, petempatan awal orang Melayu di Datok Keramat sudah wujud seawal tahun 1705, lapan puluh satu tahun sebelum kedatangan pengaruh Syarikat Hindia Timur Inggeris.
            <br><br>
            Identiti moden negeri ini mula terbentuk setelah British mengambil alih pulau tersebut dan kemudiannya meraih Seberang Perai (yang dinamakan Province Wellesley) pada tahun 1800 melalui satu perjanjian dengan Sultan Dhiauddin Mukarram Shah II. Dari zaman prasejarah hingga ke era perdagangan antarabangsa, Pulau Pinang telah berkembang menjadi negeri yang kaya dengan warisan dan kepelbagaian budaya.
            <div class="intro-divider"></div>
            Dalam portal Metaverse ini, lokasi telah diklasifikasikan kepada <span class="intro-highlight">5 Zon Utama</span> untuk memudahkan navigasi digital anda meneroka khazanah warisan Pulau Pinang secara sistematik.
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏰 UNESCO", "🕌 AGAMA", "🎨 SENI", "🌿 ALAM", "🍜 MAKANAN"])

    def render_grid(items, cols=3):
        columns = st.columns(cols)
        for i, item in enumerate(items):
            with columns[i % cols]:
                place_card_clickable(item)

    with tab1:
        render_grid(["Fort Cornwallis", "Penang Town Hall", "St. George's Church", "Armenian Street", "Cheong Fatt Tze Mansion", "Pinang Peranakan Mansion", "Clan Jetties of Penang", "Leong San Tong Khoo Kongsi", "Penang State Museum"])

    with tab2:
        render_grid(["Kapitan Keling Mosque", "Snake Temple", "Wat Chaiyamangalaram", "Kek Lok Si Temple"], 2)

    with tab3:
        render_grid(["Rumah P. Ramlee", "Little India Penang"], 2)

    with tab4:
        render_grid(["Balik Pulau", "Pulau Betong", "Bukit Bendera", "Tropical Spice Garden", "Batu Ferringhi", "Penang War Museum"])

    with tab5:
        render_grid(["Hameediyah Restaurant", "Asam Laksa", "Char Kuetiau"])