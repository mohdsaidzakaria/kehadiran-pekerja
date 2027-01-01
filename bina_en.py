#!/usr/bin/env python3
"""Bina en.html daripada index.html. Ubah index.html dahulu, kemudian jalankan: python3 bina_en.py"""
P = r'''
<html lang="ms">|<html lang="en">
<title>Kehadiran pekerja subcon</title>|<title>Subcon worker attendance</title>
<p>Projek JPS|<p>JPS Project
<a id="lang" href="en.html" lang="en">English</a>|<a id="lang" href="index.html" lang="ms">Bahasa Malaysia</a>
<option value="">Semua subcon</option>|<option value="">All subcons</option>
>Keluar</button>|>Log out</button>
aria-label="Bahagian"|aria-label="Sections"
#hari">Harian<|#hari">Daily<
#kad">Bulanan<|#kad">Monthly<
id="tgaji">Gaji<|id="tgaji">Wages<
#pekerja">Pekerja<|#pekerja">Workers<
id="tkadar">Kadar<|id="tkadar">Rates<
own?'Tetapan':'Kadar'|own?'Settings':'Rates'
id="tlog">Sejarah<|id="tlog">History<
Memuatkan rekod…|Loading records…
Memuatkan sejarah…|Loading history…
'<p class="mut">Memuatkan…|'<p class="mut">Loading…
['Ahad','Isnin','Selasa','Rabu','Khamis','Jumaat','Sabtu']|['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
['Januari','Februari','Mac','April','Mei','Jun','Julai','Ogos','September','Oktober','November','Disember']|['January','February','March','April','May','June','July','August','September','October','November','December']
{P:'Hadir',H:'½ hari',C:'Cuti gaji',A:'Tak hadir'}|{P:'Present',H:'½ day',C:'Paid leave',A:'Absent'}
{b:'Hari biasa',r:'Hari rehat',p:'Cuti umum'}|{b:'Normal day',r:'Rest day',p:'Public holiday'}
textContent='Urungkan'|textContent='Undo'
Tidak disimpan. Semak talian internet dan cuba lagi.|Not saved. Check your internet connection and try again.
Tidak disimpan. Hari ini sudah disahkan dan dikunci.|Not saved. This day is verified and locked.
Tidak disimpan. Hanya hari ini dan 3 hari sebelumnya boleh diisi.|Not saved. Only today and the 3 days before can be filled in.
Permohonan ini baru berubah. Semak semula.|This request has just changed. Please check it again.
Tidak disimpan. Akaun ini tiada kebenaran.|Not saved. This account has no permission.
Nama ini sudah ada.|This name already exists.
Tidak disimpan. Semak maklumat dan cuba lagi.|Not saved. Check the details and try again.
Hari ini sudah disahkan dan dikunci. Hubungi jurutera untuk pembetulan.|This day is verified and locked. Contact the engineer for corrections.
Hanya rekod hari ini dan 3 hari sebelumnya boleh diisi. Hubungi jurutera untuk tarikh lain.|Only today and the 3 days before can be filled in. Contact the engineer for other dates.
Tambah subcon dahulu|Add a subcon first
Setiap subcon dapat pautan dan PIN sendiri, dan nampak pekerja dia sahaja. Selepas itu kau atau subcon boleh masukkan nama pekerja.|Each subcon gets their own link and PIN, and sees only their own workers. After that, you or the subcon can enter worker names.
data-a="tosub">Tambah subcon<|data-a="tosub">Add subcon<
Mula dengan senarai pekerja|Start with the worker list
'Masukkan nama pekerja.':'Masukkan nama pekerja dan kadar gaji sehari.'} Selepas itu kehadiran boleh diisi setiap hari di sini.|'Enter worker names.':'Enter worker names and daily rates.'} Attendance can then be filled in here every day.
data-a="tonew">Tambah pekerja<|data-a="tonew">Add worker<
aria-label="Hari sebelum"|aria-label="Previous day"
aria-label="Hari berikut"|aria-label="Next day"
data-a="now">Hari ini<|data-a="now">Today<
aria-label="Jenis hari"|aria-label="Day type"
</b>hadir<|</b>present<
</b>tak hadir<|</b>absent<
</b>jam OT<|</b>OT hours<
</b>belum diisi<|</b>not filled in<
Tanda ${left} yang belum diisi sebagai hadir|Mark ${left} not filled in as present
'Kad '+w.card|'Card '+w.card
Belum diluluskan</span>|Not approved yet</span>
Lewat ${late} min|${late} min late
<label>Masuk<input type="time"|<label>In<input type="time"
<label>Keluar<input type="time"|<label>Out<input type="time"
<label>OT (jam)|<label>OT (hours)
<label class="nt">Catatan|<label class="nt">Note
✓ Disahkan jurutera|✓ Verified by engineer
Diubah jurutera selepas disahkan|Changed by engineer after verification
Belum disahkan jurutera|Not verified by engineer yet
Kiraan kepala aku|My headcount
Tak sama: rekod ${c}, kau kira ${hd}|Mismatch: record ${c}, you counted ${hd}
>Buka kunci<|>Unlock<
<label>Bulan<|<label>Month<
<label>Tempoh<|<label>Period<
>Sebulan penuh<|>Full month<
>1 hingga 15<|>1 to 15<
>16 hingga akhir bulan<|>16 to month end<
.getDate()} hingga ${D|.getDate()} to ${D
1 = sehari, ½ = separuh hari, C = cuti bergaji, X = tak hadir. Angka kecil ialah jam OT. Tekan petak untuk buka hari itu. Petak pudar belum disahkan dan belum dikira.|1 = full day, ½ = half day, C = paid leave, X = absent. Small numbers are OT hours. Tap a box to open that day. Faded boxes are not verified and not counted yet.
<th class="name">Pekerja</th>|<th class="name">Worker</th>
<th>Hari</th>|<th>Days</th>
ST[r.s]:'belum diisi'|ST[r.s]:'not filled in'
<p>Jumlah gaji ${S.sub?esc(S.sub):'semua subcon'}|<p>Total wages, ${S.sub?esc(S.sub):'all subcons'}
${P.rows.length} pekerja, ${T('day')} hari kerja, ${T('ot')} jam OT|${P.rows.length} workers, ${T('day')} days worked, ${T('ot')} OT hours
${P.gaps} rekod pekerja belum diisi.|${P.gaps} worker records not filled in.
${P.unv} rekod harian subcon belum disahkan, jadi belum dikira.|${P.unv} daily subcon records not verified, so not counted yet.
>Sahkan dengan sebab<|>Verify with reason<
Subcon belum isi kehadiran.|Subcon has not filled in attendance.
✓ Disahkan, ${c} hadir|✓ Verified, ${c} present
Bilangan tak sama?|Count is different?
Bulan ini sudah ditutup selepas gaji dibayar. Buka semula bulan untuk buat pembetulan.|This month was closed after wages were paid. Reopen the month to make corrections.
Tidak disimpan. Bulan ini sudah ditutup.|Not saved. This month is closed.
Masih ada hari belum disahkan atau pekerja belum diluluskan.|Some days are not verified or some workers are not approved yet.
Bulan ini belum habis.|This month has not ended yet.
Tiada rekod untuk ditutup.|There are no records to close.
'Tiada rekod':`|'No record':`
. Bulan ditutup.<|. Month closed.<
Belum disahkan, jadi belum dikira dalam gaji:|Not verified, so not counted in wages yet:
Subcon belum isi kehadiran:|Subcon has not filled in attendance:
Kehadiran belum diisi:|Attendance not filled in:
>dan ${L.length-6} lagi<|>and ${L.length-6} more<
Kalau tiada kerja pada hari itu, tanda Tak hadir atau Cuti gaji.|If there was no work that day, mark Absent or Paid leave.
Tekan sekali lagi untuk tutup bulan|Press again to close the month
Tekan sekali lagi untuk buka semula|Press again to reopen
Bulan ditutup. Gaji bulan ini dibekukan.|Month closed. Wages for this month are frozen.
'Bulan dibuka semula'|'Month reopened'
✓ Bulan ini ditutup pada|✓ This month was closed on
Subcon tutup bulan ini selepas gaji dibayar. Kehadiran tidak boleh diubah.|The subcon closed this month after paying wages. Attendance cannot be changed.
Gaji bulan ini dibekukan. Perubahan kadar atau gandaan tidak mengubahnya.|Wages for this month are frozen. Changes to rates or multipliers do not affect it.
>Buka semula bulan<|>Reopen month<
<b>Tutup bulan</b>|<b>Close month</b>
Tutup selepas gaji dibayar, supaya jumlah bulan ini tidak berubah lagi. Semua hari perlu disahkan jurutera dahulu.|Close after wages are paid, so the total for this month no longer changes. The engineer must verify all days first.
Boleh ditutup selepas bulan ini habis dan semua hari disahkan jurutera.|Can be closed after the month ends and the engineer has verified all days.
>Tutup bulan ini<|>Close this month<
${kos(x)} pekerja belum diisi. Tekan Buka kunci supaya subcon boleh isi.|${kos(x)} workers not filled in. Press Unlock so the subcon can fill them in.
Sahkan selepas kerja habis, supaya jam keluar dan OT sudah lengkap.|Verify after work ends, so time out and OT are complete.
'Sahkan semula':'Sahkan'} ${here(S.date,x.name)} hadir|'Verify again:':'Verify'} ${here(S.date,x.name)} present
Disahkan. Kehadiran sudah dikira.|Verified. Attendance is now counted.
Rekod baru berubah. Semak semula bilangan hadir.|The record just changed. Check the number present again.
${o.tunda} hari belum disahkan|${o.tunda} days not verified
', belum disahkan':''|', not verified':''
['Belum disahkan',julat|['Not verified',julat
${P.wait} pekerja belum diluluskan dan tidak dikira.|${P.wait} workers not approved and not counted.
${P.miss} hari kiraan kepala tidak sama dengan rekod.|${P.miss} days where the headcount does not match the record.
Ada pekerja tanpa kadar gaji.|Some workers have no daily rate.
>Belum ada kadar gaji<|>No daily rate yet<
'Semak dahulu:':'Semak sebelum bayar:'|'Check first:':'Check before paying:'
Muat turun PDF|Download PDF
CSV untuk Excel|CSV for Excel
Salin untuk WhatsApp|Copy for WhatsApp
['Pekerja','Hari','OT (jam)','Gaji hari','Gaji OT','Elaun/tolakan','Bersih']|['Worker','Days','OT (hours)','Day pay','OT pay','Allowance/deduction','Net']
))} sehari`|))} per day`
${o.leave} cuti`|${o.leave} leave`
data-l="Hari"|data-l="Days"
data-l="Gaji hari"|data-l="Day pay"
data-l="Gaji OT"|data-l="OT pay"
data-l="Elaun/tolakan"|data-l="Allowance/deduction"
data-l="Bersih"|data-l="Net"
Tiada rekod kehadiran dalam tempoh ini.|No attendance records in this period.
Pendahuluan, potongan dan elaun|Advances, deductions and allowances
<label>Pekerja<select|<label>Worker<select
<label>Jenis<|<label>Type<
>Pendahuluan</option>|>Advance</option>
>Potongan</option>|>Deduction</option>
>Elaun</option>|>Allowance</option>
<label>Tarikh<|<label>Date<
<label>Jumlah (RM)|<label>Amount (RM)
<label>Catatan<input id="f-an"|<label>Note<input id="f-an"
<button class="go">Tambah</button>|<button class="go">Add</button>
{adv:'pendahuluan',cut:'potongan',plus:'elaun'}|{adv:'advance',cut:'deduction',plus:'allowance'}
>Padam<|>Delete<
Tiada dalam tempoh ini.|None in this period.
'Ubah maklumat pekerja'|'Edit worker'
'Tampal senarai pekerja':'Pekerja'|'Paste worker list':'Workers'
'Satu pekerja satu baris: nama, jawatan':'Satu pekerja satu baris: nama, jawatan, kadar sehari'|'One worker per line: name, trade':'One worker per line: name, trade, daily rate'
Nama pekerja, Tukang besi${|Worker name, Bar bender${
>Tambah semua<|>Add all<
>Batal<|>Cancel<
<label>Nama<|<label>Name<
<label>Jawatan<|<label>Trade<
<label>No. kad<|<label>Card no.<
>Kadar sehari (RM)|>Daily rate (RM)
>Kadar baru bermula|>New rate starts
>Masih kerja<|>Still working<
>Sudah berhenti<|>Left<
'Simpan':'Tambah pekerja'|'Save':'Add worker'
Kadar baru dikira dari tarikh bermula. Gaji sebelum tarikh itu tidak berubah.|The new rate applies from the start date. Wages before that date do not change.
>Tampal senarai<|>Paste a list<
Pekerja baru perlu gambar muka. Pekerja baru dan perubahan maklumat perlu diluluskan jurutera dahulu. Kadar gaji tidak perlu kelulusan dan tidak dipaparkan kepada jurutera.|New workers need a face photo. The engineer must approve new workers and changes to details first. Pay rates need no approval and are not shown to the engineer.
 <span class="red">berhenti</span>| <span class="red">left</span>
Mohon ubah kepada:|Requested change to:
Pekerja baru, belum diluluskan|New worker, not approved yet
>Luluskan<|>Approve<
>Tolak<|>Reject<
>Ubah</button>|>Edit</button>
Belum ada pekerja.|No workers yet.
'Waktu kerja':'Kadar gandaan gaji'|'Working hours':'Pay multipliers'
>Simpan waktu<|>Save hours<
'Mula kerja'|'Work starts'
'Tamat kerja'|'Work ends'
'Jam kerja biasa sehari'|'Normal hours per day'
'OT hari biasa (x)'|'OT, normal day (x)'
'Kerja hari rehat (x)'|'Work, rest day (x)'
'OT hari rehat (x)'|'OT, rest day (x)'
'Kerja cuti umum (x)'|'Work, public holiday (x)'
'OT cuti umum (x)'|'OT, public holiday (x)'
>Simpan kadar<|>Save rates<
Kadar gaji, gandaan dan elaun ditetapkan oleh subcon dalam app masing-masing.|Pay rates, multipliers and allowances are set by each subcon in their own app.
Gaji sejam = kadar sehari ÷ ${esc(cfg.hours)} jam. Waktu kerja ${esc(cfg.start)} hingga ${esc(cfg.end)} ditetapkan jurutera. Menukar gandaan di sini mengubah kiraan semua bulan yang belum ditutup.|Hourly pay = daily rate ÷ ${esc(cfg.hours)} hours. Working hours ${esc(cfg.start)} to ${esc(cfg.end)} are set by the engineer. Changing multipliers here changes the calculation for all months that are not closed.
OT dikira automatik selepas ${esc(cfg.end)}, dibundarkan turun kepada setiap 30 minit, dan boleh diubah pada setiap rekod.|OT is counted automatically after ${esc(cfg.end)}, rounded down to 30 minutes, and can be changed on each record.
Ahad dikira hari rehat. Cuti umum ikut senarai cuti Selangor di bawah, dan jurutera boleh ubah untuk sesuatu hari di bahagian Harian. Pekerja yang tidak kerja pada cuti umum perlu ditanda Cuti gaji untuk dibayar. Lewat hanya ditanda, gaji tidak dipotong automatik. Subcon hanya boleh isi hari ini dan 3 hari sebelumnya, dan tidak boleh ubah hari yang sudah disahkan.|Sundays count as rest days. Public holidays follow the Selangor list below, and the engineer can change a day in Daily. Workers who do not work on a public holiday must be marked Paid leave to be paid. Lateness is only flagged, pay is not cut automatically. Subcons can only fill in today and the 3 days before, and cannot change verified days.
'PIN baharu untuk '|'New PIN for '
<label>Nama subcon|<label>Subcon name
PIN (6 angka)|PIN (6 digits)
'Tukar PIN':'Tambah subcon'|'Change PIN':'Add subcon'
Catat PIN sebelum tekan butang. PIN tidak boleh dilihat semula, hanya boleh ditukar.|Write down the PIN before you press the button. It cannot be shown again, only changed.
akses ditutup|access closed
>Salin pautan<|>Copy link<
'Kehadiran pekerja '+x.name|'Worker attendance '+x.name
PIN akan dihantar berasingan.|The PIN will be sent separately.
>Hantar di WhatsApp<|>Send on WhatsApp<
>Tukar PIN</button>|>Change PIN</button>
'Tutup akses':'Buka semula akses'|'Close access':'Reopen access'
Belum ada subcon.|No subcons yet.
Sejarah tidak dapat dimuatkan.|History could not be loaded.
{start:'Mula',end:'Tamat',hours:'Jam sehari',ot:'OT biasa',r:'Kerja rehat',rOt:'OT rehat',p:'Kerja cuti umum',pOt:'OT cuti umum'}|{start:'Start',end:'End',hours:'Hours per day',ot:'OT normal',r:'Rest day work',rOt:'Rest day OT',p:'Holiday work',pOt:'Holiday OT'}
Tiada perubahan nilai|No values changed
Tukar PIN jurutera|Change engineer PIN
<label>PIN sekarang|<label>Current PIN
<label>PIN baru|<label>New PIN
<label>Ulang PIN baru|<label>Repeat new PIN
>Tukar PIN aku<|>Change my PIN<
Sekurang-kurangnya 6 aksara. Phone atau laptop lain yang sedang log masuk akan dikeluarkan.|At least 6 characters. Other phones or laptops that are logged in will be logged out.
Dua PIN baru itu tidak sama.|The two new PINs do not match.
PIN sekarang salah.|The current PIN is wrong.
PIN jurutera sudah ditukar.|The engineer PIN has been changed.
PIN mungkin belum ditukar. Semak talian internet dan cuba lagi.|The PIN may not have changed. Check your internet connection and try again.
anyPay()?'Gaji':'Laporan'|anyPay()?'Wages':'Report'
Isi kiraan kepala dahulu.|Enter the headcount first.
Kiraan tidak sama. Betulkan rekod atau tulis sebab.|The counts do not match. Correct the record or write a reason.
Perlu gambar muka sebelum diluluskan.|A face photo is needed before approval.
aria-label="Gambar ${|aria-label="Photo of ${
Betulkan rekod, atau tulis sebab|Correct the record, or write a reason
>Tutup</button>|>Close</button>
Gambar tidak dapat dibaca. Cuba ambil semula.|The photo could not be read. Try taking it again.
>Gambar muka<|>Face photo<
>Buka kamera<|>Open camera<
'Ambil semula'|'Take again'
alt="Gambar yang baru diambil"|alt="The photo you just took"
Mohon tukar gambar|Requested a new photo
Tiada gambar muka. Tekan Ubah untuk ambil gambar.|No face photo. Press Edit to take one.
Tandakan persetujuan pekerja dahulu.|Tick the consent box first.
Maklumat disimpan, tetapi gambar gagal dihantar. Ambil gambar semula.|Details saved, but the photo was not sent. Please take it again.
Jumlah kehadiran ${S.sub?esc(S.sub):subs.length===1?esc(subs[0].name):'semua subcon'}|Total attendance, ${S.sub?esc(S.sub):subs.length===1?esc(subs[0].name):'all subcons'}
<div class="big">${T('day')} hari kerja</div>|<div class="big">${T('day')} days worked</div>
<p>${P.rows.length} pekerja, ${T('ot')} jam OT|<p>${P.rows.length} workers, ${T('ot')} OT hours
:['Pekerja','Hari','OT (jam)'])|:['Worker','Days','OT (hours)'])
Semakan tuntutan subcon|Subcon claim check
Bandingkan rekod terakhir yang subcon isi dengan rekod selepas kau sahkan.|Compares the last record the subcon entered with the record after you verified it.
Lebih tuntut ${o.n} daripada ${o.v} hari, ${o.e} orang-hari|Over-claimed on ${o.n} of ${o.v} days, ${o.e} man-days
Tiada lebihan dalam ${o.v} hari disahkan|No over-claims in ${o.v} verified days
Belum ada hari disahkan dalam tempoh ini.|No verified days in this period yet.
`Backup terakhir ${bkAge()} hari lalu.`:'Backup terakhir hari ini.'|`Last backup ${bkAge()} days ago.`:'Last backup today.'
Belum pernah backup.|Never backed up.
>Pilih folder backup<|>Choose backup folder<
>Backup sekarang<|>Back up now<
>Tukar folder<|>Change folder<
>Muat turun backup<|>Download backup<
Pilih folder sekali di laptop. Selepas itu backup dibuat sendiri sekali sehari bila app dibuka di laptop itu.|Choose a folder once on your laptop. After that, a backup is made once a day when the app is opened on that laptop.
Backup automatik ke folder perlu Chrome atau Edge di laptop. Di sini, backup dimuat turun sebagai fail.|Automatic backup to a folder needs Chrome or Edge on a laptop. Here, the backup downloads as a file.
?'Ya':'Tidak'|?'Yes':'No'
`Kehadiran ${m}.csv`|`Attendance ${m}.csv`
['Tarikh','Subcon','Pekerja','Jawatan','Status','Masuk','Keluar','OT (jam)','Catatan','Disahkan']|['Date','Subcon','Worker','Trade','Status','In','Out','OT (hours)','Note','Verified']
Kebenaran folder diperlukan untuk backup.|Folder permission is needed for the backup.
Backup disimpan dalam folder.|Backup saved in the folder.
Backup dimuat turun.|Backup downloaded.
Backup gagal. Semak folder dan talian internet.|Backup failed. Check the folder and your internet connection.
<h2>Tukar nama subcon<|<h2>Rename subcon<
>Simpan nama<|>Save name<
Pautan dan PIN tidak berubah.|The link and PIN do not change.
<h2>Padam ${|<h2>Delete ${
Semua pekerja, gambar, rekod kehadiran dan rekod gaji subcon ini akan dipadam. Ia tidak boleh dikembalikan dalam app.|All of this subcon's workers, photos, attendance and wage records will be deleted. This cannot be undone in the app.
pekerja</b> didaftarkan di bawah subcon ini.|workers</b> registered under this subcon.
>Padam subcon<|>Delete subcon<
Kalau subcon ini sudah habis kerja, guna Tutup akses. Rekodnya kekal.|If this subcon has finished work, use Close access. Their records stay.
>Tukar nama<|>Rename<
>Padam pekerja<|>Delete worker<
Tekan sekali lagi untuk padam'|Press again to delete'
'Pekerja dipadam'|'Worker deleted'
'Nama ditukar'|'Name changed'
'Subcon dipadam'|'Subcon deleted'
Nama tidak sama. Subcon tidak dipadam.|The name does not match. The subcon was not deleted.
Pekerja ini sudah ada rekod. Tukar status kepada Sudah berhenti.|This worker already has records. Change the status to Left.
const hn=h=>h.name;|const hn=h=>h.en\|\|h.name;
?'Cuti umum':'Cuti diganti'|?'Public holiday':'Holiday moved to another day'
Tanda ${left} sebagai cuti gaji|Mark ${left} as paid leave
' pekerja ditanda cuti gaji'|' workers marked as paid leave'
Cuti umum Selangor|Selangor public holidays
Tiada cuti akan datang dalam senarai. Tambah cuti tahun baru.|No upcoming holidays in the list. Add the holidays for the new year.
<label>Tarikh cuti<|<label>Holiday date<
<label>Nama cuti<|<label>Holiday name<
>Tambah cuti<|>Add holiday<
>boleh berubah<|>may change<
>diganti<|>replaced<
aria-label="Tarikh baru"|aria-label="New date"
>Simpan tarikh<|>Save date<
textContent='Tekan sekali lagi'|textContent='Press again'
'Cuti dipadam'|'Holiday deleted'
'Cuti ditambah'|'Holiday added'
Cuti jatuh Ahad. Tambah juga cuti gantinya.|This falls on a Sunday. Add its replacement holiday too.
Tarikh cuti ditukar. Semak juga hari kedua atau cuti gantinya.|Holiday date changed. Check its second day or replacement too.
Tarikh itu sudah ada cuti lain.|That date already has another holiday.
aria-label="Kalendar"|aria-label="Calendar"
aria-label="Bulan sebelum"|aria-label="Previous month"
aria-label="Bulan berikut"|aria-label="Next month"
', sudah disahkan':st?', ada rekod':''|', verified':st?', has records':''
</i>Disahkan<|</i>Verified<
(diganti hari lain)|(replaced by another day)
(boleh berubah)|(may change)
aria-label="Sahkan jenis hari"|aria-label="Confirm day type"
<b>Tukar kepada ${|<b>Change to ${
. Hari ini akan dikira sebagai ${DT[tanya.t]} untuk semua pekerja, semua subcon.|. This day will be counted as ${DT[tanya.t]} for all workers, all subcons.
>Ya, tukar<|>Yes, change<
data-a="tno" id="b-tno">Batal<|data-a="tno" id="b-tno">Cancel<
<b>Jenis hari sudah ditukar</b> daripada ${DT[asal(S.date)]} kepada ${DT[t]}.|<b>Day type has been changed</b> from ${DT[asal(S.date)]} to ${DT[t]}.
>Kembali kepada ${|>Back to ${
Jenis hari kembali kepada asal|Day type is back to its default
</i>Belum disahkan<|</i>Not verified yet<
Dikira cuti umum secara automatik.|Counted as public holidays automatically.
id="c-x">Tutup<|id="c-x">Close<
<h1>Kehadiran Pekerja</h1>|<h1>Worker Attendance</h1>
Gambar dan nombor pengenalan dipadam|Photos and ID numbers deleted
Pekerja setuju gambar dan nombor pengenalannya disimpan untuk semakan kehadiran dan gaji|The worker agrees to their photo and ID number being kept for attendance and wage checks
'Laporan Kehadiran Pekerja'|'Worker Attendance Report'
'Ringkasan Kehadiran dan Gaji Pekerja'|'Worker Attendance and Wages Summary'
'Butiran Tarikh Kehadiran'|'Attendance Dates in Detail'
'Sejarah Perubahan Kehadiran'|'Attendance Change History'
>Padam gambar dan no. IC<|>Delete photos and ID numbers<
Gambar, no. IC atau pasport dan PIN tidak termasuk.|Photos, IC or passport numbers and PINs are not included.
'Subcon','Pekerja','Jawatan','No. kad','Kadar sehari','Hari kerja','Cuti bergaji','OT jam','Gaji hari','Gaji OT','Elaun/tolakan','Gaji bersih','Tarikh hadir','Tarikh ½ hari','Tarikh cuti bergaji','Tarikh tidak hadir','Tiada rekod','Belum disahkan','Tarikh OT'|'Subcon','Worker','Trade','Card no.','Daily rate','Days worked','Paid leave','OT hours','Day pay','OT pay','Allowance/deduction','Net pay','Dates present','½ day dates','Paid leave dates','Dates absent','No record','Not verified','OT dates'
'Bil','Pekerja','Tarikh hadir','Tarikh ½ hari','Cuti bergaji','Tarikh tidak hadir','Tiada rekod','Belum disahkan','OT mengikut tarikh','Jumlah hari'|'No.','Worker','Dates present','½ day dates','Paid leave','Dates absent','No record','Not verified','OT by date','Total days'
['Hadir',julat|['Present',julat
['½ hari',julat|['½ day',julat
['Cuti bergaji',julat|['Paid leave',julat
['Tidak hadir',julat|['Absent',julat
['Tiada rekod',julat|['No record',julat
+num(r.ot)+' jam)'|+num(r.ot)+' hours)'
x[0]==='Tidak hadir'|x[0]==='Absent'
x[1]\|\|'Tiada'}|x[1]\|\|'None'}
>Tarikh hadir dan tidak hadir<|>Dates present and absent<
Tunjuk no. IC atau pasport penuh dalam PDF|Show full IC or passport numbers in the PDF
'Dijana '|'Generated '
'Muka surat '|'Page '
Nombor dalam jadual ialah tarikh dalam bulan |Numbers in the table are dates in 
'. Disahkan jurutera: '|'. Verified by engineer: '
'. Belum disahkan: '|'. Not verified: '
(julat(ok)\|\|'tiada')|(julat(ok)\|\|'none')
(julat(no)\|\|'tiada')|(julat(no)\|\|'none')
(own?'Semua':|(own?'All':
'IC':'Pasport')+' ••••'|'IC':'Passport')+' ••••'
:'Pasport '+n|:'Passport '+n
<label>Pengenalan<|<label>Identification<
>Kad pengenalan (IC)<|>Identity card (IC)<
>Pasport</option>|>Passport</option>
<label>No. IC atau pasport<|<label>IC or passport no.<
'Tersimpan: ••••'|'Saved: ••••'
No. IC mesti 12 angka yang betul.|The IC number must be a valid 12 digits.
'No. pasport tidak betul.'|'The passport number is not valid.'
Maklumat lain disimpan. No. IC atau pasport ini sudah didaftarkan untuk pekerja lain.|Other details were saved. This IC or passport number is already registered to another worker.
No. IC atau pasport tidak betul.|The IC or passport number is not valid.
Mohon tukar kepada: |Requested change to: 
Paparan nombor penuh direkod dalam Sejarah.|Viewing the full number is recorded in History.
Nombor tidak dapat dipaparkan. Cuba lagi.|The number could not be shown. Try again.
Tiada no. IC atau pasport|No IC or passport number
Mohon tukar pengenalan: |Requested ID change: 
>Papar no. penuh<|>Show full no.<
'Tiada no. pengenalan'|'No ID number'
data-v="">‹ Semua subcon<|data-v="">‹ All subcons<
/${q.length} hadir`|/${q.length} present`
b=v==='ok'?'✓ Disahkan'|b=v==='ok'?'✓ Verified'
kosong+' belum diisi'|kosong+' not filled in'
?'Belum disahkan':''].filter|?'Not verified':''].filter
T('day')+' hari kerja';b=`${P.rows.length} pekerja, |T('day')+' days worked';b=`${P.rows.length} workers, 
${P.rows.length} pekerja, ${T('ot')} jam OT`;|${P.rows.length} workers, ${T('ot')} OT hours`;
' hari belum disahkan'|' days not verified'
' pekerja belum diluluskan'|' workers not approved'
'Lebih tuntut '+e+' hari'|'Over-claimed on '+e+' days'
on.length+' pekerja'|on.length+' workers'
' sudah berhenti'|' left'
' menunggu kelulusan':''}|' awaiting approval':''}
>Lihat pekerja ›<|>View workers ›<
Laporan gabungan untuk simpanan kau. Untuk satu subcon, buka subcon itu dan muat turun laporan dia.|Combined report for your own records. For one subcon, open that subcon and download their report.
PDF semua subcon|PDF for all subcons
CSV semua subcon|CSV for all subcons
'<h2>Pekerja</h2>|'<h2>Workers</h2>
Pilih subcon untuk lihat, tambah atau luluskan pekerja.|Choose a subcon to view, add or approve workers.
Sejarah perubahan|Change history
Siapa ubah, bila, dan apa yang berubah. Rekod ini tidak boleh dipadam dalam app.|Who changed what, and when. These entries cannot be deleted in the app.
?'kosong':'')|?'empty':'')
?'Semua subcon':'')|?'All subcons':'')
<label>Masa<|<label>Time<
<label>Perkara<|<label>Subject<
<label>Diubah oleh<|<label>Changed by<
<label>Cari nama<|<label>Search name<
o('0','Hari ini'|o('0','Today'
'7 hari lepas'|'Last 7 days'
'30 hari lepas'|'Last 30 days'
'Semua masa'|'All time'
'Semua perkara'|'All subjects'
o('hadir','Kehadiran'|o('hadir','Attendance'
'Sahkan dan kiraan'|'Verification and headcount'
o('pekerja','Pekerja'|o('pekerja','Workers'
o('akses','Akses subcon'|o('akses','Subcon access'
'Semua orang'|'Everyone'
'Subcon sahaja'|'Subcons only'
'Jurutera sahaja'|'Engineer only'
>PDF sejarah<|>History PDF<
>CSV sejarah<|>History CSV<
?'Hari ini, ':d===add(T,-1)?'Semalam, ':''|?'Today, ':d===add(T,-1)?'Yesterday, ':''
${g.x.length} pekerja: |${g.x.length} workers: 
Rekod untuk ${|Record for ${
'(subcon dipadam)'|'(deleted subcon)'
<dt>Asal</dt>|<dt>Was</dt>
?'Baru':'Jadi'|?'Now':'Set'
Diubah ${g.x.length} kali, lihat semua|Changed ${g.x.length} times, see all
Tiada perubahan untuk pilihan ini.|No changes for this selection.
['Masa','Diubah oleh','Perkara','Subcon','Pekerja','Tarikh rekod','Asal','Baru']|['Time','Changed by','Subject','Subcon','Worker','Record date','Was','Now']
fn='Sejarah '+(S.sub\|\|'semua subcon')|fn='History '+(S.sub\|\|'all subcons')
+' perubahan'|+' changes'
Fail tidak dapat dibuat. Cuba lagi.|The file could not be made. Try again.
>Papar lagi<|>Show more<
Pautan disalin.|Link copied.
Tidak dapat disalin. Tekan lama pada pautan.|Could not copy. Press and hold the link.
' pekerja ditanda hadir'|' workers marked present'
toast('Dipadam'|toast('Deleted'
anyPay()?'Gaji':'Kehadiran'} ${S.sub\|\|'semua subcon'}*|anyPay()?'Wages':'Attendance'} ${S.sub\|\|'all subcons'}*
${o.day} hari, OT ${o.ot} jam$|${o.day} days, OT ${o.ot} hours$
*Jumlah: |*Total: 
Disalin. Tampal dalam WhatsApp.|Copied. Paste it into WhatsApp.
Tidak dapat disalin pada peranti ini.|Could not copy on this device.
Menyediakan PDF…|Preparing PDF…
PDF tidak dapat dibuat. Cuba lagi.|The PDF could not be made. Try again.
anyPay()?'Gaji':'Kehadiran'} ${(S.sub\|\|'semua subcon')|anyPay()?'Wages':'Attendance'} ${(S.sub\|\|'all subcons')
c:' 16-akhir'|c:' 16-end'
Muat turun tidak dibuat.|The download was not made.
'Projek JPS Bukit|'JPS Project Bukit
(S.sub\|\|'Semua')|(S.sub\|\|'All')
'Tempoh: '|'Period: '
DRAF: ada rekod yang perlu disemak|DRAFT: some records need checking
['Bil','Pekerja','No. kad','Kadar (RM)','Hari','Cuti','OT (jam)','Gaji hari (RM)','Gaji OT (RM)','Elaun/ tolakan (RM)','Bersih (RM)','Tandatangan']|['No.','Worker','Card no.','Rate (RM)','Days','Leave','OT (hours)','Day pay (RM)','OT pay (RM)','Allowance/ deduction (RM)','Net (RM)','Signature']
['','Jumlah'|['','Total'
'Disediakan oleh (Subcon)','Disemak oleh (Site Engineer)','Diluluskan oleh'|'Prepared by (Subcon)','Checked by (Site Engineer)','Approved by'
['Nama:','Tarikh:']|['Name:','Date:']
msg='Disimpan'|msg='Saved'
Dihantar untuk kelulusan jurutera|Sent to the engineer for approval
Kadar sehari tidak betul untuk: |Daily rate is not valid for: 
' pekerja ditambah'|' workers added'
'PIN ditukar':'Subcon ditambah. Hantar pautan dan PIN kepada dia.'|'PIN changed':'Subcon added. Send them the link and PIN.'
Rekod terkini belum dapat dicapai. Semak talian internet.|The latest records could not be reached. Check your internet connection.
Pautan ini tidak sah atau aksesnya sudah ditutup. Minta pautan baharu daripada jurutera.|This link is not valid or its access has been closed. Ask the engineer for a new link.
PIN salah. Cuba lagi.|Wrong PIN. Try again.
Terlalu banyak cubaan. Cuba semula selepas 15 minit.|Too many attempts. Try again after 15 minutes.
PIN jurutera mesti sekurang-kurangnya 6 aksara.|The engineer PIN must be at least 6 characters.
Buka dengan pautan kau|Open with your link
Tampal pautan yang kau terima daripada jurutera projek.|Paste the link you received from the project engineer.
<label>Pautan<|<label>Link<
>Teruskan<|>Continue<
'Cipta PIN jurutera'|'Create the engineer PIN'
Pilih PIN atau kata laluan untuk kau sendiri, sekurang-kurangnya 6 aksara. Jangan beri kepada subcon.|Choose a PIN or password for yourself, at least 6 characters. Do not give it to subcons.
Masukkan PIN untuk buka rekod kehadiran.|Enter your PIN to open the attendance records.
'PIN baharu':'PIN'|'New PIN':'PIN'
<label>Ulang PIN|<label>Repeat PIN
<button class="go">Masuk</button>|<button class="go">Log in</button>
Tiada sambungan</h2><p>Semak talian internet kau.|No connection</h2><p>Check your internet connection.
>Cuba lagi<|>Try again<
Pautan itu tidak lengkap. Salin semula seluruh pautan.|That link is incomplete. Copy the whole link again.
Dua PIN itu tidak sama.|The two PINs do not match.
Tiada sambungan. Cuba lagi.|No connection. Try again.
'''
TR = r'''const WHAT={'Kehadiran':'Attendance','Tutup bulan':'Close month','Buka bulan':'Reopen month','Waktu kerja':'Working hours','Jenis hari':'Day type','Cuti umum':'Public holiday','Sahkan hari':'Verify day','Buka kunci':'Unlock','Kiraan kepala':'Headcount','Pekerja baru':'New worker','Pekerja baru (menunggu kelulusan)':'New worker (awaiting approval)','Ubah pekerja':'Edit worker','Mohon ubah pekerja':'Worker change request','Luluskan pekerja':'Approve worker','Tolak permohonan':'Reject request','Pendahuluan/potongan/elaun':'Advance/deduction/allowance','Kadar gandaan':'Pay multipliers','Subcon baru':'New subcon','Akses subcon':'Subcon access','PIN jurutera':'Engineer PIN','Nama subcon':'Subcon name','Padam subcon':'Delete subcon','Padam pekerja':'Delete worker','Gambar pekerja':'Worker photo','Nombor pengenalan':'ID number'};
const WORD={'Hari biasa':'Normal day','Hari rehat':'Rest day','Cuti umum':'Public holiday','asal':'default','Disahkan dan dikunci':'Verified and locked','Disahkan':'Verified','Dibuka semula':'Reopened','Dipadam':'Deleted','PIN ditukar':'PIN changed','Akses ditutup':'Access closed','Akses dibuka':'Access opened','Gambar dimuat naik':'Photo added','Gambar baru menunggu kelulusan':'New photo awaiting approval','Semua gambar dipadam':'All photos deleted','Semua gambar dan nombor pengenalan dipadam':'All photos and ID numbers deleted','Mod: kira gaji':'Mode: calculate wages','Mod: kehadiran sahaja':'Mode: attendance only','Jurutera tapak':'Site engineer','kosong':'empty'};
const tr=(t,k)=>{t=t||'';if(k==='what')return WHAT[t]||t;if(WORD[t])return WORD[t];
  if(/ bulan$/.test(k))return t.replace(/ ditutup$/,' closed').replace('Dibuka semula','Reopened');
  if(k==='Sahkan hari')return t.replace(/^kiraan (\d+), rekod (\d+)$/,'counted $1, record $2').replace(/^Disahkan dan dikunci, (\d+) hadir/,'Verified and locked, $1 present').replace(/^Disahkan dan dikunci: /,'Verified and locked: ');
  if(k==='Padam subcon')return t.replace(/^(\d+) pekerja, (\d+) rekod kehadiran$/,'$1 workers, $2 attendance records');
  if(k==='Nombor pengenalan')return t.replace(/^Pasport /,'Passport ').replace('(menunggu kelulusan)','(awaiting approval)').replace(/^Nombor penuh dilihat \((\d+) pekerja\)$/,'Full number viewed ($1 workers)');
  if(k==='Kehadiran')return t.replace(/^(Hadir|½ hari|Cuti gaji|Tak hadir)/,m=>({Hadir:'Present','½ hari':'½ day','Cuti gaji':'Paid leave','Tak hadir':'Absent'})[m]).replace(/, OT ([\d.]+) jam/,', OT $1 hours');
  if(k==='Pendahuluan/potongan/elaun')return t.replace(/^(Pendahuluan|Potongan|Elaun|adv|cut|plus)/,m=>({Pendahuluan:'Advance',Potongan:'Deduction',Elaun:'Allowance',adv:'Advance',cut:'Deduction',plus:'Allowance'})[m]);
  if(/pekerja|permohonan/i.test(k||''))return t.replace(/(RM[\d.]+) dari (\d{4}-)/g,'$1 from $2').replace(/, kad /,', card ').replace(/, berhenti$/,', left');return t};'''
s = open('index.html', encoding='utf-8').read()
pairs = []
for line in P.strip('\n').split('\n'):
    # "|||'" ialah '||' asal diikuti pemisah; "\|" ialah '|' biasa
    if line.startswith("||'"):
        a, b = line.split("|||", 1); b = '||' + b
    else:
        a, b = [x.replace('\0', '|') for x in line.replace('\\|', '\0').split('|', 1)]
    pairs.append((a, b))
miss = [a for a, _ in pairs if a not in s]
if miss: raise SystemExit('Teks tiada dalam index.html:\n' + '\n'.join(miss))
hook = "const tr=t=>t||'';"
assert s.count(hook) == 1
s = s.replace(hook, '\0TR\0')
for n, (a, b) in enumerate(sorted(pairs, key=lambda x: -len(x[0]))): s = s.replace(a, f'\1{n}\1')
for n, (a, b) in enumerate(sorted(pairs, key=lambda x: -len(x[0]))): s = s.replace(f'\1{n}\1', b)
open('en.html', 'w', encoding='utf-8').write(s.replace('\0TR\0', TR))
print('en.html siap,', len(pairs), 'teks')
