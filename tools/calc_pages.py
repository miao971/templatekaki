"""Free OT + salary calculator in three languages. Called by tools/build.py; maths lives in tools/calc.js."""
import html, pathlib
E = html.escape
HERE = pathlib.Path(__file__).resolve().parent
PATHS = {"en": "ot-calculator-malaysia/", "ms": "ms/kalkulator-ot-gaji/", "zh": "zh/ot-calculator/"}
NAMES = {"en": "English", "ms": "Bahasa Melayu", "zh": "中文"}

CSS = """
nav .links{display:flex;flex-wrap:wrap}.lg{display:flex;gap:6px;flex-wrap:wrap;margin-top:16px}.lg a{padding:8px 14px;min-height:40px;border-radius:999px;box-shadow:inset 0 0 0 1px #ffffff55;text-decoration:none;font-size:14px}.lg a[aria-current]{background:var(--acc);color:#1d1503;font-weight:600}
.hero{padding-bottom:30px}.hero p{margin-bottom:0}
.cg{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px;align-items:start;padding:28px 0}
.wrap{max-width:1120px}.prose{max-width:760px}
form h2,#result h2{font-size:20px;margin:0 0 12px}fieldset{border:0;padding:0;margin:0 0 26px}legend{font:800 20px "Plus Jakarta Sans",sans-serif;padding:0;margin-bottom:10px}
.f{display:grid;grid-template-columns:minmax(0,1fr) 124px;gap:4px 14px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line)}
.f small{display:block;color:var(--mute);font-size:14px;line-height:1.4}.f input,.f select{width:100%;min-height:44px;font:600 16px Inter,sans-serif;padding:0 12px;border-radius:10px;border:1px solid var(--mute);background:var(--card);color:var(--ink)}
.f input[type=number]{text-align:right;appearance:textfield;-moz-appearance:textfield}.f input::-webkit-inner-spin-button{display:none}
.f.wide{grid-template-columns:minmax(0,1fr) minmax(0,1.2fr)}.f input[aria-invalid=true]{border:2px solid #c9342b}
.ck{display:flex;gap:12px;align-items:flex-start;padding:12px 0}.ck input{width:22px;height:22px;flex:none;margin:2px 0 0;accent-color:var(--teal2)}.ck small{display:block;color:var(--mute);font-size:14px;line-height:1.4}
:is(input,select,button,a,summary):focus-visible{outline:3px solid var(--acc);outline-offset:2px}
#result{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;position:sticky;top:16px}
#result table{width:100%;border-collapse:collapse}#result td{padding:6px 0;vertical-align:top}#result td:last-child{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums;padding-left:12px}
#result tr.sum td{font-weight:700;border-top:1px solid var(--line)}#result tbody+tbody:before{content:"";display:block;height:12px}
#result tr.net td{border-top:8px solid var(--card);background-clip:padding-box;font:800 20px "Plus Jakarta Sans",sans-serif;background:var(--mint);color:#0b4f4a;padding:12px}#result tr.net td:first-child{border-radius:10px 0 0 10px}#result tr.net td:last-child{border-radius:0 10px 10px 0}
.mini{color:var(--mute);font-size:14px;margin:10px 0}.act{display:flex;gap:10px;flex-wrap:wrap}.act .btn,#clear{border:0;cursor:pointer;font-family:inherit}.b3{background:var(--teal2);color:#fff}.b4{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--mute)}
.warn{background:#ffe9b0;color:#4d3600;border-radius:10px;padding:10px 14px;margin:0 0 10px;font-size:15px}
[hidden]{display:none!important}
.up{background:var(--teal);color:#fff;border-radius:14px;padding:22px;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:6px 0 24px}.up p{margin:6px 0 0;color:#cfe8e3;max-width:44em}.up h2{margin:0;font-size:22px}
.bar{display:none}.tw{overflow-x:auto}.tw table{width:100%;border-collapse:collapse}.tw th,.tw td{text-align:left;padding:9px 12px 9px 0;border-bottom:1px solid var(--line)}
@media(max-width:820px){.cg{grid-template-columns:minmax(0,1fr)}#result{position:static}.f.wide{grid-template-columns:minmax(0,1fr)}
.bar{display:flex;justify-content:space-between;gap:12px;position:fixed;inset:auto 0 0;z-index:2;background:var(--teal);color:#fff;padding:10px 20px calc(10px + env(safe-area-inset-bottom));font-size:14px}.bar b{display:block;font-size:18px;font-variant-numeric:tabular-nums}.bar span:last-child{text-align:right}footer{padding-bottom:150px}.wa{bottom:calc(76px + env(safe-area-inset-bottom))}}
"""

# link from this tool to the tax relief checker
TAX = {"en": ("Filing tax for 2026? See how much relief you can still claim before 31 December:", "free tax relief checker", "tax-relief-calculator-malaysia/"),
       "ms": ("Nak tuntut pelepasan cukai 2026? Semak baki sebelum 31 Disember:", "semak pelepasan cukai percuma", "ms/kalkulator-pelepasan-cukai/"),
       "zh": ("要报 2026 年的税？看看 12 月 31 日之前还能用多少减免：", "免费报税减免计算器", "zh/tax-relief-calculator/")}
T = {}
T["en"] = dict(
 title="OT Calculator Malaysia 2026 – Overtime, EPF, SOCSO, PCB & Net Pay",
 desc="Free OT calculator for Malaysia. Work out overtime, rest day and public holiday pay, then EPF, SOCSO, EIS, PCB and take-home pay. No sign-up.",
 h1="OT & Salary Calculator Malaysia", intro="Type in the salary and hours. You get the overtime pay, EPF, SOCSO, EIS, PCB and what the staff member takes home. Free, no sign-up.",
 home="Home", crumb="OT calculator", nav=["All templates", "Free tools", "Custom", "Contact"],
 pay="Salary", basic="Monthly basic salary (RM)", allow="Fixed allowances (RM)", allow_s="Counted in the OT rate. Leave out travel allowance and claims.",
 hours="Normal working hours per day", hours_s="Without the meal break. Usually 8.", who="Employee", whos=["Malaysian / PR, under 60", "Malaysian, 60 and above", "Foreign worker"],
 sk="Lindung 24 Jam (SKBBK)", sk_s="Paid by the employee. Untick for a Malaysian who opted out. Compulsory for foreign workers.",
 wd="Normal working day", ot="OT hours this month", rd="Rest day", half="Days worked, up to half the normal hours", half_s="Each one pays half a day", full="Days worked, more than half the normal hours", full_s="Each one pays 1 day",
 rot="Extra hours beyond normal hours", x="Paid at {}× the hourly rate", phh="Public holiday", phd="Days worked", phd_s="Each one pays 2 days, on top of the monthly salary", clear="Clear all",
 res="Result", r_wage="Salary + fixed allowances", l=["OT, normal day", "Rest day, half days", "Rest day, full days", "Rest day, extra hours", "Public holiday", "Public holiday, extra hours"],
 extra="Total OT and extra pay", gross="Gross pay", epf="EPF", soc="SOCSO", eis="EIS", sks="Lindung 24 Jam", net="Take-home pay", cost="Employer's total cost", er="Employer's share: ",
 tax="PCB (income tax)", year="Pay month", years=["2026", "2027 (new rates)"], fam="Family status", fams=["Single", "Married, spouse not working", "Married, spouse working", "Divorced or widowed", "Not tax resident (flat 30%)"], kids="Children under 18", kids_s="Only those this employee claims. RM2,000 relief each.", pcbl="PCB (estimate)",
 pcb="PCB is an estimate for the usual case: the same pay every month from January, with no bonus, zakat or extra reliefs. Unpaid leave and other deductions are not included.", copy="Copy result", ok="Copied. Paste it into WhatsApp or email.", no="Could not copy. Please select the result and copy it yourself.",
 w_bad="Check the box marked in red: it needs a number that is 0 or more.", w_hours="Enter the normal working hours per day to get the hourly rate.", w_min="This basic salary is below the RM1,700 minimum wage for full-time staff.",
 w_act="Wages above RM4,000: the Employment Act may not require OT pay, though some jobs such as manual labour are still covered. Check the contract.", w_max="Over 104 OT hours in a month, the usual legal limit.",
 bar=["OT and extra pay", "Take-home"], up_h="Paying more than one staff member?", up_p="Our Payroll template for Excel and Google Sheets does this for everyone each month and prints the payslips. You only type in the PCB amount. From RM12.99, one-time payment.", up_b="See the Payroll template", up_r="Boss or HR? Payroll template →",
 how="How OT is calculated in Malaysia", how_p=["Daily rate = monthly wages ÷ 26. Hourly rate = daily rate ÷ normal hours per day. The 26 is fixed, however many days the month has.", "Example: RM2,600 a month, 8 hours a day. The daily rate is RM100 and the hourly rate is RM12.50."],
 th=["When", "Minimum pay", "At RM2,600"], rows=[["Normal day, after normal hours", "1.5 × hourly rate", "RM18.75 an hour"], ["Rest day, up to half the normal hours", "Half a day's pay", "RM50.00"], ["Rest day, more than half the normal hours", "1 day's pay", "RM100.00"], ["Rest day, beyond normal hours", "2 × hourly rate", "RM25.00 an hour"], ["Public holiday, normal hours", "2 extra days' pay", "RM200.00"], ["Public holiday, beyond normal hours", "3 × hourly rate", "RM37.50 an hour"]],
 q="Questions", faq=[["Is OT subject to EPF?", "No. Overtime, rest day and public holiday work pay is left out when working out EPF. It does count for SOCSO and EIS, and this calculator handles both."],
  ["Do I divide by 26 or 30?", "For OT, divide the monthly wages by 26. Dividing by 30 gives a lower rate and underpays the staff member."],
  ["Is everyone entitled to OT?", "The Employment Act gives OT pay to employees with wages up to RM4,000 a month, and to some jobs such as manual labour above that. Above RM4,000, check the employment contract."],
  ["How is PCB worked out here?", "We use LHDN's computerised formula, treating this month's pay as the same every month from January. EPF, the individual relief, and spouse and child relief are included. If there was a bonus, zakat, a TP1 form, a mid-year start or very different pay in earlier months, the real PCB will differ. Use LHDN's own PCB calculator for the final amount."],
  ["Why is the PCB RM0?", "Either the yearly income after reliefs is too low to be taxed, or the PCB comes to less than RM10, which employers do not deduct."],
  ["What changes in 2027?", "LHDN's 2027 specification raises the individual relief from RM9,000 to RM12,000 and lowers two tax bands, so PCB drops for most people who pay it from January 2027."],
  ["Is my salary information saved or sent anywhere?", "No. The sums run in your own browser. Your figures stay in this browser tab and are not sent to us."]],
 note="Rates checked on 19 December 2026. Covers monthly-paid staff under the Employment Act 1955 (Peninsular Malaysia and Labuan). Does not cover permanent residents aged 60 and above, or special PERKESO cases such as staff who first contribute late in their career. This is an estimate, not legal advice, so please confirm with JTKSM, KWSP and PERKESO before paying.")
T["ms"] = dict(
 title="Kalkulator OT Malaysia 2026 – Kira OT, KWSP, PERKESO, PCB & Gaji Bersih",
 desc="Kalkulator OT percuma. Kira kerja lebih masa, hari rehat dan cuti umum, kemudian KWSP, PERKESO, SIP, PCB dan gaji bersih. Tak perlu daftar.",
 h1="Kalkulator OT & Gaji Malaysia", intro="Masukkan gaji dan jam kerja. Terus nampak bayaran OT, KWSP, PERKESO, SIP, PCB dan gaji bersih pekerja. Percuma, tak perlu daftar.",
 home="Laman utama", crumb="Kalkulator OT", nav=["Semua template", "Alat percuma", "Tempahan khas", "Hubungi"],
 pay="Gaji", basic="Gaji pokok sebulan (RM)", allow="Elaun tetap (RM)", allow_s="Dikira dalam kadar OT. Jangan masukkan elaun perjalanan dan tuntutan.",
 hours="Jam kerja biasa sehari", hours_s="Tidak termasuk waktu rehat. Biasanya 8.", who="Pekerja", whos=["Warganegara / PR, bawah 60", "Warganegara, 60 ke atas", "Pekerja asing"],
 sk="Lindung 24 Jam (SKBBK)", sk_s="Dibayar oleh pekerja. Buang tanda jika pekerja tempatan sudah pilih keluar. Wajib untuk pekerja asing.",
 wd="Hari kerja biasa", ot="Jam OT bulan ini", rd="Hari rehat", half="Hari bekerja, hingga separuh waktu biasa", half_s="Setiap satu dibayar setengah hari gaji", full="Hari bekerja, lebih separuh waktu biasa", full_s="Setiap satu dibayar 1 hari gaji",
 rot="Jam tambahan selepas waktu biasa", x="Dibayar {}× kadar sejam", phh="Cuti umum", phd="Hari bekerja", phd_s="Setiap satu dibayar 2 hari gaji, selain gaji bulanan", clear="Kosongkan",
 res="Keputusan", r_wage="Gaji + elaun tetap", l=["OT hari biasa", "Hari rehat, separuh hari", "Hari rehat, sehari penuh", "Hari rehat, jam tambahan", "Cuti umum", "Cuti umum, jam tambahan"],
 extra="Jumlah OT dan bayaran tambahan", gross="Gaji kasar", epf="KWSP", soc="PERKESO", eis="SIP (EIS)", sks="Lindung 24 Jam", net="Gaji bersih", cost="Jumlah kos majikan", er="Syer majikan: ",
 tax="PCB (cukai pendapatan)", year="Bulan gaji", years=["2026", "2027 (kadar baharu)"], fam="Status keluarga", fams=["Bujang", "Berkahwin, pasangan tidak bekerja", "Berkahwin, pasangan bekerja", "Bercerai atau kematian pasangan", "Bukan pemastautin cukai (30%)"], kids="Anak bawah 18 tahun", kids_s="Anak yang dituntut oleh pekerja ini sahaja. Pelepasan RM2,000 seorang.", pcbl="PCB (anggaran)",
 pcb="PCB ialah anggaran untuk keadaan biasa: gaji sama setiap bulan dari Januari, tanpa bonus, zakat atau pelepasan tambahan. Cuti tanpa gaji dan potongan lain belum dikira.", copy="Salin keputusan", ok="Sudah disalin. Tampal di WhatsApp atau emel.", no="Tak dapat salin. Sila pilih keputusan dan salin sendiri.",
 w_bad="Semak kotak bertanda merah: masukkan nombor 0 atau lebih.", w_hours="Masukkan jam kerja biasa sehari untuk dapatkan kadar sejam.", w_min="Gaji pokok ini bawah gaji minimum RM1,700 untuk pekerja sepenuh masa.",
 w_act="Gaji melebihi RM4,000: Akta Kerja mungkin tidak mewajibkan bayaran OT, tetapi sesetengah kerja seperti buruh kasar masih dilindungi. Semak kontrak.", w_max="Lebih 104 jam OT sebulan, iaitu had biasa di sisi undang-undang.",
 bar=["OT dan tambahan", "Gaji bersih"], up_h="Nak kira untuk ramai pekerja?", up_p="Template Payroll kami untuk Excel dan Google Sheets kira gaji semua pekerja setiap bulan dan cetak slip gaji. Anda cuma isi jumlah PCB. Dari RM12.99, bayar sekali sahaja.", up_b="Lihat template Payroll", up_r="Bos atau HR? Template Payroll →",
 how="Cara kira OT di Malaysia", how_p=["Kadar sehari = gaji bulanan ÷ 26. Kadar sejam = kadar sehari ÷ jam kerja biasa sehari. Angka 26 ini tetap, tak kira berapa hari dalam bulan itu.", "Contoh: gaji RM2,600 sebulan, 8 jam sehari. Kadar sehari RM100 dan kadar sejam RM12.50."],
 th=["Bila", "Bayaran minimum", "Gaji RM2,600"], rows=[["Hari biasa, selepas waktu kerja", "1.5 × kadar sejam", "RM18.75 sejam"], ["Hari rehat, hingga separuh waktu biasa", "Setengah hari gaji", "RM50.00"], ["Hari rehat, lebih separuh waktu biasa", "1 hari gaji", "RM100.00"], ["Hari rehat, selepas waktu biasa", "2 × kadar sejam", "RM25.00 sejam"], ["Cuti umum, waktu biasa", "Tambahan 2 hari gaji", "RM200.00"], ["Cuti umum, selepas waktu biasa", "3 × kadar sejam", "RM37.50 sejam"]],
 q="Soalan lazim", faq=[["OT kena potong KWSP?", "Tidak. Bayaran OT, kerja hari rehat dan cuti umum tidak dikira untuk KWSP. Tetapi ia dikira untuk PERKESO dan SIP. Kalkulator ini sudah ambil kira kedua-duanya."],
  ["Bahagi 26 atau 30?", "Untuk OT, bahagikan gaji bulanan dengan 26. Kalau bahagi 30, kadarnya lebih rendah dan pekerja terkurang bayar."],
  ["Semua pekerja layak dapat OT?", "Akta Kerja memberi hak OT kepada pekerja bergaji hingga RM4,000 sebulan, dan sesetengah kerja seperti buruh kasar walaupun melebihi had itu. Jika gaji lebih RM4,000, semak kontrak kerja."],
  ["Macam mana PCB dikira di sini?", "Kami guna formula pengiraan berkomputer LHDN, dengan anggapan gaji sama setiap bulan dari Januari. KWSP, pelepasan individu, pasangan dan anak sudah diambil kira. Kalau ada bonus, zakat, borang TP1, mula kerja pertengahan tahun atau gaji bulan lepas jauh berbeza, PCB sebenar akan berbeza. Guna kalkulator PCB LHDN untuk jumlah muktamad."],
  ["Kenapa PCB RM0?", "Sama ada pendapatan setahun selepas pelepasan terlalu rendah untuk dikenakan cukai, atau PCB kurang daripada RM10, yang tidak perlu dipotong oleh majikan."],
  ["Apa yang berubah pada 2027?", "Spesifikasi LHDN 2027 menaikkan pelepasan individu daripada RM9,000 kepada RM12,000 dan menurunkan kadar dua kumpulan cukai. Jadi PCB turun untuk kebanyakan pekerja yang membayarnya mulai Januari 2027."],
  ["Maklumat gaji saya disimpan atau dihantar?", "Tidak. Semua kiraan dibuat dalam pelayar anda. Angka anda kekal dalam tab ini dan tidak dihantar kepada kami."]],
 note="Kadar disemak pada 19 Disember 2026. Untuk pekerja bergaji bulanan di bawah Akta Kerja 1955 (Semenanjung Malaysia dan Labuan). Tidak meliputi pemastautin tetap (PR) berumur 60 ke atas, atau kes khas PERKESO seperti pekerja yang lewat mula mencarum. Ini anggaran, bukan nasihat undang-undang. Sila sahkan dengan JTKSM, KWSP dan PERKESO sebelum membayar.")
T["zh"] = dict(
 title="马来西亚 OT 计算器 2026 – 加班费、EPF、SOCSO、PCB 和实领工资",
 desc="免费马来西亚 OT 计算器。算出加班、休息日和公共假期工资，再扣 EPF、SOCSO、EIS、PCB，马上看到实领工资。不用注册。",
 h1="马来西亚 OT 和薪水计算器", intro="填薪水和工时，马上看到加班费、EPF、SOCSO、EIS、PCB，还有员工实际领多少。免费，不用注册。",
 home="首页", crumb="OT 计算器", nav=["全部模板", "免费工具", "定制", "联络"],
 pay="薪水", basic="每月底薪 (RM)", allow="固定津贴 (RM)", allow_s="会算进 OT 时薪。交通津贴和报销不要放进来。",
 hours="每天正常工时", hours_s="不包括吃饭时间，一般是 8。", who="员工", whos=["公民 / PR，60 岁以下", "公民，60 岁或以上", "外劳"],
 sk="Lindung 24 Jam (SKBBK)", sk_s="由员工付。本地员工如果已经选择退出，就取消打勾。外劳必须缴。",
 wd="平常工作天", ot="这个月的 OT 小时", rd="休息日", half="做了几天（不超过半天工时）", half_s="每次算半天工资", full="做了几天（超过半天工时）", full_s="每次算 1 天工资",
 rot="超过正常工时的小时", x="按时薪 {} 倍算", phh="公共假期", phd="做了几天", phd_s="每天另加 2 天工资，月薪照付", clear="全部清空",
 res="结果", r_wage="底薪 + 固定津贴", l=["平日 OT", "休息日，半天", "休息日，全天", "休息日，超时", "公共假期", "公共假期，超时"],
 extra="OT 和额外工资总数", gross="总工资", epf="EPF", soc="SOCSO", eis="EIS", sks="Lindung 24 Jam", net="实领工资", cost="老板总成本", er="老板缴的 ",
 tax="PCB（所得税）", year="发薪月份", years=["2026 年", "2027 年（新税率）"], fam="家庭状况", fams=["单身", "已婚，配偶没工作", "已婚，配偶有工作", "离婚或丧偶", "非税务居民（固定 30%）"], kids="18 岁以下的孩子", kids_s="只算由这位员工申报的孩子，每个减免 RM2,000。", pcbl="PCB（估算）",
 pcb="PCB 是常规情况的估算：从 1 月起每个月工资一样，没有花红、zakat 或额外减免。无薪假和其他扣款还没算。", copy="复制结果", ok="复制好了，可以贴到 WhatsApp 或电邮。", no="复制不到，请自己选取结果再复制。",
 w_bad="请检查红框的格子：要填 0 或以上的数字。", w_hours="请填每天正常工时，才能算出时薪。", w_min="这个底薪低于全职员工的最低薪金 RM1,700。",
 w_act="工资超过 RM4,000：劳工法令不一定规定要付 OT，不过体力劳动等工作仍受保障。请看雇佣合约。", w_max="一个月 OT 超过 104 小时，已经超出一般的法定上限。",
 bar=["OT 和额外工资", "实领工资"], up_h="不止一个员工？", up_p="我们的 Payroll 模板（Excel 和 Google Sheets）每个月帮你算好全部员工的工资，还能打印 payslip，PCB 只需填入金额。RM12.99 起，一次过付款。", up_b="看 Payroll 模板", up_r="老板 / HR？看 Payroll 模板 →",
 how="马来西亚 OT 怎样算", how_p=["日薪 = 月薪 ÷ 26，时薪 = 日薪 ÷ 每天正常工时。不管那个月有几天，都是除以 26。", "例子：月薪 RM2,600，每天 8 小时。日薪是 RM100，时薪是 RM12.50。"],
 th=["什么时候做", "最低工资", "月薪 RM2,600"], rows=[["平日，超过正常工时", "时薪 × 1.5", "每小时 RM18.75"], ["休息日，不超过半天工时", "半天工资", "RM50.00"], ["休息日，超过半天工时", "1 天工资", "RM100.00"], ["休息日，超过正常工时", "时薪 × 2", "每小时 RM25.00"], ["公共假期，正常工时内", "另加 2 天工资", "RM200.00"], ["公共假期，超过正常工时", "时薪 × 3", "每小时 RM37.50"]],
 q="常见问题", faq=[["OT 要扣 EPF 吗？", "不用。OT、休息日和公共假期的工作工资都不算进 EPF，但要算进 SOCSO 和 EIS。这个计算器已经分开处理。"],
  ["除以 26 还是 30？", "算 OT 要用月薪除以 26。除以 30 会算低，员工就少拿了。"],
  ["每个员工都有 OT 吗？", "劳工法令规定，月薪 RM4,000 或以下的员工有 OT；体力劳动等工作就算超过也有。超过 RM4,000 的其他员工，要看雇佣合约。"],
  ["这里的 PCB 怎样算？", "用 LHDN 的电脑计算公式，假设从 1 月起每个月工资一样，已经算进 EPF、个人、配偶和孩子的减免。如果有花红、zakat、TP1 表格、年中才入职，或者之前几个月的工资差很多，实际的 PCB 会不同。最后的数额请用 LHDN 的 PCB 计算器确认。"],
  ["为什么 PCB 是 RM0？", "可能是全年收入扣掉减免后还不用缴税，也可能是 PCB 少于 RM10，老板不用扣。"],
  ["2027 年有什么改变？", "LHDN 的 2027 年规格把个人减免从 RM9,000 提高到 RM12,000，也调低两个税级的税率，所以从 2027 年 1 月起，大多数有缴 PCB 的人会少扣一些。"],
  ["我填的薪水会被保存或传出去吗？", "不会。全部在你自己的浏览器里计算，数字只留在这个分页，不会传给我们。"]],
 note="费率在 2026 年 12 月 19 日核对。适用于 1955 年劳工法令下的月薪员工（西马和纳闽）。不包括 60 岁或以上的永久居民 (PR)，也不包括较迟才开始缴 PERKESO 等特殊情况。结果只是估算，不是法律意见，付款前请向 JTKSM、KWSP 和 PERKESO 确认。")


def build(page, site, org, ld_css=CSS):
    """Return [(path, html)] for the three languages."""
    js = (HERE / "calc.js").read_text(encoding="utf-8") + (HERE / "calc_ui.js").read_text(encoding="utf-8")
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{site}{PATHS[k]}">' for h, k in
                   [("en-MY", "en"), ("ms-MY", "ms"), ("zh-MY", "zh"), ("x-default", "en")])
    out = []
    for k, t in T.items():
        path = PATHS[k]
        root = "../" * path.count("/")

        def num(name, label, small="", step="0.5", val="", top=""):
            sm = f'<small id="s-{name}">{E(small)}</small>' if small else ""
            d = f' aria-describedby="s-{name}"' if small else ""
            return (f'<div class="f"><label for="{name}">{E(label)}{sm}</label><input id="{name}" name="{name}" type="number" inputmode="decimal" '
                    f'min="0" step="{step}" value="{val}" placeholder="0"{d}{top}></div>')

        def sel(name, label, vals, names):
            return (f'<div class="f wide"><label for="{name}">{E(label)}</label><select id="{name}" name="{name}">'
                    + "".join(f'<option value="{v}">{E(n)}</option>' for v, n in zip(vals, names)) + "</select></div>")

        def row(o, label, cls="", id_=""):
            return f'<tr{" class=" + chr(34) + cls + chr(34) if cls else ""}{" id=" + chr(34) + id_ + chr(34) if id_ else ""}><td>{E(label)}</td><td data-o="{o}"></td></tr>'
        keys = ["ot", "restHalf", "restFull", "restOt", "ph", "phOt"]
        langs = "".join(f'<a href="{root}{PATHS[j]}" lang="{j}" hreflang="{j}"{" aria-current=" + chr(34) + "page" + chr(34) if j == k else ""}>{NAMES[j]}</a>' for j in PATHS)
        body = f"""<div class="hero">
<div class="crumb"><a href="{root}">{E(t['home'])}</a> › {E(t['crumb'])}</div>
<h1>{E(t['h1'])}</h1>
<p>{E(t['intro'])}</p>
<div class="lg">{langs}</div>
</div></div></header>
<main class="wrap">
<div class="cg">
<form id="calc" novalidate autocomplete="off">
<fieldset><legend>{E(t['pay'])}</legend>
{num("basic", t['basic'], step="0.01", val="2600")}
{num("allow", t['allow'], t['allow_s'], step="0.01")}
{num("hours", t['hours'], t['hours_s'], val="8", top=' max="12"')}
{sel("who", t['who'], ["local", "senior", "foreign"], t['whos'])}
<div class="ck"><input type="checkbox" id="sk" name="sk" checked aria-describedby="s-sk"><label for="sk">{E(t['sk'])}<small id="s-sk">{E(t['sk_s'])}</small></label></div>
</fieldset>
<fieldset><legend>{E(t['tax'])}</legend>
{sel("year", t['year'], ["2026", "2027"], t['years'])}
{sel("fam", t['fam'], ["single", "spouse", "working", "solo", "nonres"], t['fams'])}
<div id="f-kids" hidden>{num("kids", t['kids'], t['kids_s'], step="1", top=' max="20"')}</div>
</fieldset>
<fieldset><legend>{E(t['wd'])}</legend>{num("ot", t['ot'], t['x'].format("1.5"), step="0.01", val="10")}</fieldset>
<fieldset><legend>{E(t['rd'])}</legend>{num("restHalf", t['half'], t['half_s'], step="1")}{num("restFull", t['full'], t['full_s'], step="1")}{num("restOt", t['rot'], t['x'].format("2"), step="0.01")}</fieldset>
<fieldset><legend>{E(t['phh'])}</legend>{num("ph", t['phd'], t['phd_s'], step="1")}{num("phOt", t['rot'], t['x'].format("3"), step="0.01")}</fieldset>
<button type="button" class="btn b4" id="clear">{E(t['clear'])}</button>
</form>
<div>
<div role="status">
{"".join(f'<p class="warn" id="w-{w}" hidden>{E(t["w_" + w])}</p>' for w in ["bad", "hours", "min", "act", "max"])}
</div>
<section id="result" aria-label="{E(t['res'])}" style="border-bottom:1px solid var(--line)">
<h2>{E(t['res'])}</h2>
<table>
<tbody>{row("wage", t['r_wage'])}{"".join(row("lines." + a, b, id_="l-" + a) for a, b in zip(keys, t['l']))}{row("extra", t['extra'], "sum")}{row("gross", t['gross'], "sum")}</tbody>
<tbody>{row("ee.epf", "− " + t['epf'])}{row("ee.socso", "− " + t['soc'])}{row("ee.eis", "− " + t['eis'])}{row("ee.sk", "− " + t['sks'])}{row("ee.pcb", "− " + t['pcbl'])}{row("net", t['net'], "net")}</tbody>
<tbody>{row("er.epf", t['er'] + t['epf'])}{row("er.socso", t['er'] + t['soc'])}{row("er.eis", t['er'] + t['eis'])}{row("cost", t['cost'], "sum")}</tbody>
</table>
<p class="mini" id="pcb">{E(t['pcb'])}</p>
<div class="act"><button type="button" class="btn b3" id="copy" data-ok="{E(t['ok'])}" data-no="{E(t['no'])}">{E(t['copy'])}</button><a class="btn b1" href="{root}templates/payroll-template-malaysia/">{E(t['up_r'])}</a></div>
<p class="mini" id="copied" role="status"></p>
</section>
</div>
</div>
<div class="up"><div><h2>{E(t['up_h'])}</h2><p>{E(t['up_p'])}</p></div><a class="btn b1" href="{root}templates/payroll-template-malaysia/">{E(t['up_b'])}</a></div>
<p>{E(TAX[k][0])} <a href="{root}{TAX[k][2]}">{E(TAX[k][1])}</a></p>
<section><div class="prose"><h2>{E(t['how'])}</h2>{"".join(f"<p>{E(x)}</p>" for x in t['how_p'])}
<div class="tw"><table><thead><tr>{"".join(f"<th>{E(x)}</th>" for x in t['th'])}</tr></thead><tbody>{"".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in t['rows'])}</tbody></table></div></div></section>
<section><div class="prose"><h2>{E(t['q'])}</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t['faq'])}</div></section>
<p class="mini prose">{E(t['note'])}</p>
</main>
<div class="bar" aria-hidden="true"><span>{E(t['bar'][0])}<b data-o="extra"></b></span><span>{E(t['bar'][1])}<b data-o="net"></b></span></div>
<script>(()=>{{
{js}}})();</script>"""
        lang = {"en": "en-MY", "ms": "ms-MY", "zh": "zh-MY"}[k]
        schema = {"@context": "https://schema.org", "@graph": [org,
            {"@type": "WebApplication", "name": t["h1"], "url": site + path, "description": t["desc"], "inLanguage": lang,
             "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MYR"}, "publisher": {"@id": site + "#org"}},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]}
        h = page(t["title"], t["desc"], path, body, schema, lang)
        h = h.replace("../../", root) if root != "../../" else h
        h = h.replace("</style>", ld_css + "</style>", 1).replace('<meta property="og:type"', alts + '\n<meta property="og:type"', 1)
        for a, b in zip(["All templates", "Free tools", "Custom", "Contact"], t["nav"]):
            h = h.replace(f">{a}</a>", f">{b}</a>", 1)
        out.append((path, h))
    return out
