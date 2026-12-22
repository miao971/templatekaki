"""Free YA2026 tax relief checker in three languages. Called by tools/build.py; maths lives in tools/tax.js (reuses calc.js tax bands).
Kept basic on purpose: the paid #14 LHDN e-Filing Record Organizer does receipts, PCB paid and refund estimate."""
import html, pathlib
import calc_pages
E = html.escape
HERE = pathlib.Path(__file__).resolve().parent
PATHS = {"en": "tax-relief-calculator-malaysia/", "ms": "ms/kalkulator-pelepasan-cukai/", "zh": "zh/tax-relief-calculator/"}
KEYS = ["life", "sport", "tour", "med", "parent", "ins", "edumed", "prs", "sspn", "study", "child", "ev"]
LIM = [2500, 1000, 1000, 10000, 8000, 3000, 4000, 3000, 8000, 7000, 3000, 2500]
PROD = "templates/lhdn-tax-relief-record-excel/"
CSS = calc_pages.CSS + "#result td small{display:block;color:var(--mute);font-size:13px}\n"

# link from this tool to the OT calculator
OT = {"en": ("Checking your payslip too?", "Free OT and salary calculator"),
      "ms": ("Nak semak gaji sekali?", "Kalkulator OT dan gaji percuma"),
      "zh": ("顺便检查工资？", "免费 OT 和工资计算器")}
T = {}
T["en"] = dict(
 title="Tax Relief Calculator Malaysia YA2026 – How Much Relief Is Left?",
 desc="Free LHDN tax relief checker for YA2026. Type what you have spent and see how much relief is left in each category before 31 December, plus a rough tax estimate.",
 h1="Tax Relief Checker Malaysia (YA2026)", intro="Type in what you have spent this year. See how much relief is still left in each category before 31 December 2026, and roughly how much tax you pay. Free, no sign-up.",
 home="Home", crumb="Tax relief checker", nav=["All templates", "Free tools", "Custom", "Contact"],
 inc="Income 2026", month="Monthly salary (RM)", bonus="Bonus and other income this year (RM)", fam="Family", fams=["Single", "Married, spouse has no income", "Married, spouse working"],
 kids="Children under 18", kids_s="Only those you claim. RM2,000 relief each.",
 spent="Spent so far in 2026 (RM)", spent_s="Leave blank what does not apply. Limit in brackets.",
 cats=[("Lifestyle", "Books, computer, phone, tablet, internet, skills courses"), ("Sports", "Sports equipment, gym fees, court rental, competition fees"),
       ("Domestic tourism", "Entrance tickets to attractions and cultural shows. New for 2026. No hotels or tour packages"),
       ("Medical: you, spouse, child", "Serious illness, fertility, vaccines, dental, health check-ups"), ("Medical: parents", "Treatment, dental and carers for parents or grandparents"),
       ("Life insurance / takaful", "Now also covers policies for your children"), ("Education and medical insurance", "For you, your spouse or child"),
       ("PRS and deferred annuity", "Private Retirement Scheme top-ups"), ("SSPN", "Net savings: deposits minus withdrawals this year"),
       ("Your own course fees", "Degree, master's, PhD or approved courses"), ("Childcare and kindergarten", "Registered centres, child 12 and under. One parent only"),
       ("EV charger, CCTV, compost machine", "Home EV charging, CCTV, food waste machines")],
 clear="Clear all", res="Relief left before 31 Dec", r_total="Total relief claimed (incl. RM9,000 self, EPF, SOCSO)", r_ci="Chargeable income", r_tax="Estimated tax YA2026",
 r_rate="Your top tax rate", r_save="Tax saved per extra RM100 of relief", r_left="Total relief left",
 w_bad="Check the box marked in red: it needs a number that is 0 or more.", w_zero="Your estimated tax is RM0, so extra relief will not save you anything this year. No need to spend more.",
 pcb="Rough estimate for a Malaysian tax resident under 60: EPF at 11%, no zakat, no PCB already paid, no business income. Each relief has conditions and receipts are needed. Do not spend just to use up a limit.",
 copy="Copy result", ok="Copied. Paste it into WhatsApp or notes.", no="Could not copy. Please select the result and copy it yourself.",
 up_r="Keep every receipt for e-Filing →", up_h="Keep your receipts in one place all year",
 up_p="Our LHDN e-Filing Record Organizer for Excel and Google Sheets keeps every receipt with a photo link, sorts reliefs by category and estimates your refund or tax to pay. At e-Filing time you just copy the totals. RM15.90, one-time payment.",
 up_b="See the e-Filing Record Organizer", bar=["Relief left", "Estimated tax"],
 q="Common questions", faq=[
  ["When is the deadline?", "Spending must be made by 31 December 2026 to count for YA2026. You claim it when you file on e-Filing from March 2027."],
  ["Why are some reliefs missing?", "This checker covers the common ones you can still spend on. First home loan interest, disability reliefs, breastfeeding equipment and children in higher education are not included. See the full list on the LHDN website."],
  ["Is EPF and SOCSO counted?", "Yes, we estimate them from your salary: EPF at 11% up to RM4,000, and SOCSO with EIS up to RM350."],
  ["Is my information saved or sent anywhere?", "No. The sums run in your own browser. Your figures stay in this browser tab and are not sent to us."]],
 note="Relief limits checked on 21 December 2026 against HASiL's YA2026 relief list. Sub-limits (vaccines, dental and check-ups RM1,000 each; skills courses RM2,000) are not checked separately. This is an estimate, not tax advice. Please confirm with LHDN.")
T["ms"] = dict(
 title="Kalkulator Pelepasan Cukai YA2026 – Berapa Baki Pelepasan Anda?",
 desc="Semak pelepasan cukai LHDN YA2026 secara percuma. Masukkan perbelanjaan anda dan lihat baki pelepasan setiap kategori sebelum 31 Disember, serta anggaran cukai.",
 h1="Kalkulator Pelepasan Cukai (YA2026)", intro="Masukkan perbelanjaan anda tahun ini. Terus nampak baki pelepasan setiap kategori sebelum 31 Disember 2026, dan anggaran cukai anda. Percuma, tak perlu daftar.",
 home="Laman utama", crumb="Kalkulator pelepasan cukai", nav=["Semua template", "Alat percuma", "Tempahan khas", "Hubungi"],
 inc="Pendapatan 2026", month="Gaji sebulan (RM)", bonus="Bonus dan pendapatan lain tahun ini (RM)", fam="Keluarga", fams=["Bujang", "Berkahwin, pasangan tiada pendapatan", "Berkahwin, pasangan bekerja"],
 kids="Anak bawah 18 tahun", kids_s="Anak yang anda tuntut sahaja. Pelepasan RM2,000 seorang.",
 spent="Sudah belanja dalam 2026 (RM)", spent_s="Biarkan kosong jika tiada. Had dalam kurungan.",
 cats=[("Gaya hidup", "Buku, komputer, telefon, tablet, internet, kursus kemahiran"), ("Sukan", "Peralatan sukan, yuran gim, sewa gelanggang, yuran pertandingan"),
       ("Pelancongan domestik", "Tiket masuk tempat pelancongan dan persembahan budaya. Baharu 2026. Bukan hotel atau pakej"),
       ("Perubatan: diri, pasangan, anak", "Penyakit serius, kesuburan, vaksin, gigi, pemeriksaan kesihatan"), ("Perubatan: ibu bapa", "Rawatan, gigi dan penjaga untuk ibu bapa atau datuk nenek"),
       ("Insurans hayat / takaful", "Kini termasuk polisi untuk anak"), ("Insurans pendidikan dan perubatan", "Untuk diri, pasangan atau anak"),
       ("PRS dan anuiti tertunda", "Tambahan Skim Persaraan Swasta"), ("SSPN", "Simpanan bersih: simpanan tolak pengeluaran tahun ini"),
       ("Yuran pengajian sendiri", "Ijazah, sarjana, PhD atau kursus yang diluluskan"), ("Taska dan tadika", "Pusat berdaftar, anak 12 tahun ke bawah. Seorang ibu atau bapa sahaja"),
       ("Pengecas EV, CCTV, mesin kompos", "Pengecas EV rumah, CCTV, mesin sisa makanan")],
 clear="Kosongkan", res="Baki pelepasan sebelum 31 Dis", r_total="Jumlah pelepasan (termasuk RM9,000 diri, KWSP, PERKESO)", r_ci="Pendapatan bercukai", r_tax="Anggaran cukai YA2026",
 r_rate="Kadar cukai tertinggi anda", r_save="Cukai dijimat bagi setiap RM100 pelepasan tambahan", r_left="Jumlah baki pelepasan",
 w_bad="Semak kotak bertanda merah: masukkan nombor 0 atau lebih.", w_zero="Anggaran cukai anda RM0, jadi pelepasan tambahan tidak menjimatkan apa-apa tahun ini. Tak perlu belanja lagi.",
 pcb="Anggaran kasar untuk pemastautin cukai warganegara bawah 60: KWSP 11%, tanpa zakat, PCB yang sudah dibayar atau pendapatan perniagaan. Setiap pelepasan ada syarat dan perlu resit. Jangan berbelanja semata-mata untuk habiskan had.",
 copy="Salin keputusan", ok="Sudah disalin. Tampal di WhatsApp atau nota.", no="Tak dapat salin. Sila pilih keputusan dan salin sendiri.",
 up_r="Simpan semua resit untuk e-Filing →", up_h="Simpan semua resit di satu tempat sepanjang tahun",
 up_p="LHDN e-Filing Record Organizer kami untuk Excel dan Google Sheets simpan setiap resit dengan pautan gambar, susun pelepasan ikut kategori dan anggar bayaran balik atau cukai perlu bayar. Bila e-Filing, salin sahaja jumlahnya. RM15.90, bayar sekali sahaja.",
 up_b="Lihat e-Filing Record Organizer", bar=["Baki pelepasan", "Anggaran cukai"],
 q="Soalan lazim", faq=[
  ["Bila tarikh akhir?", "Perbelanjaan mesti dibuat sebelum 31 Disember 2026 untuk YA2026. Anda tuntut semasa e-Filing mulai Mac 2027."],
  ["Kenapa ada pelepasan yang tiada?", "Kalkulator ini meliputi pelepasan biasa yang masih boleh dibelanjakan. Faedah pinjaman rumah pertama, pelepasan OKU, peralatan penyusuan dan anak di IPT tidak dimasukkan. Lihat senarai penuh di laman LHDN."],
  ["KWSP dan PERKESO dikira?", "Ya, kami anggar daripada gaji anda: KWSP 11% hingga RM4,000, dan PERKESO dengan SIP hingga RM350."],
  ["Maklumat saya disimpan atau dihantar?", "Tidak. Kiraan berjalan dalam pelayar anda sendiri. Angka anda kekal dalam tab ini dan tidak dihantar kepada kami."]],
 note="Had pelepasan disemak pada 21 Disember 2026 berdasarkan senarai pelepasan YA2026 HASiL. Had kecil (vaksin, gigi dan pemeriksaan RM1,000 setiap satu; kursus kemahiran RM2,000) tidak disemak berasingan. Ini anggaran, bukan nasihat cukai. Sila sahkan dengan LHDN.")
T["zh"] = dict(
 title="马来西亚报税减免计算器 YA2026 – 你的减免还剩多少？",
 desc="免费查 LHDN YA2026 个人所得税减免。输入今年已花的钱，马上看到每一项减免在 12 月 31 日前还剩多少额度，以及大概要缴多少税。",
 h1="个人所得税减免计算器（YA2026）", intro="输入你今年已经花的钱，马上看到每一项减免在 2026 年 12 月 31 日前还剩多少额度，以及大概要缴多少税。免费，不用注册。",
 home="首页", crumb="报税减免计算器", nav=["全部模板", "免费工具", "定制", "联系"],
 inc="2026 年收入", month="月薪 (RM)", bonus="今年的花红和其他收入 (RM)", fam="家庭", fams=["单身", "已婚，配偶没有收入", "已婚，配偶有工作"],
 kids="18 岁以下的孩子", kids_s="只算由你申报的孩子，每个减免 RM2,000。",
 spent="2026 年已经花的钱 (RM)", spent_s="不适用的留空。括号里是上限。",
 cats=[("生活 Lifestyle", "书本、电脑、手机、平板、网络、技能课程"), ("运动", "运动器材、健身房会费、场地租金、比赛报名费"),
       ("国内旅游", "景点和文化表演门票。2026 年新增。不包括酒店和旅行配套"),
       ("医药：自己、配偶、孩子", "严重疾病、生育治疗、疫苗、牙科、身体检查"), ("医药：父母", "父母或祖父母的治疗、牙科和看护费用"),
       ("人寿保险 / 家庭回教保险", "现在也包括为孩子买的保单"), ("教育和医药保险", "自己、配偶或孩子"),
       ("PRS 和递延年金", "私人退休计划的存款"), ("SSPN", "净存款：今年的存款减去提款"),
       ("自己的学费", "学士、硕士、博士或认可课程"), ("托儿所和幼儿园", "注册中心，孩子 12 岁或以下。只限父母其中一人"),
       ("电动车充电器、CCTV、堆肥机", "家用电动车充电、CCTV、厨余处理机")],
 clear="全部清除", res="12 月 31 日前还剩的减免", r_total="减免总额（含个人 RM9,000、EPF、SOCSO）", r_ci="应课税收入", r_tax="YA2026 估计税额",
 r_rate="你的最高税率", r_save="每多 RM100 减免可省的税", r_left="剩余减免总额",
 w_bad="请检查红框：需要填 0 或以上的数字。", w_zero="你的估计税额是 RM0，今年再多减免也省不到钱，不用为了减免多花钱。",
 pcb="只是粗略估算，适用于 60 岁以下的大马税务居民：EPF 以 11% 计算，不含 zakat、已扣的 PCB 和生意收入。每项减免都有条件，也需要收据。不要只为了用完额度而花钱。",
 copy="复制结果", ok="已复制，可以贴到 WhatsApp 或笔记。", no="无法复制，请自己选取结果后复制。",
 up_r="整年的收据都存好，报税更轻松 →", up_h="整年的收据存在同一个地方",
 up_p="我们的 LHDN e-Filing Record Organizer（Excel 和 Google Sheets）记录每张收据和照片链接，按类别整理减免，并估算退税或要补缴的税。e-Filing 时直接照抄总数就好。RM15.90，一次过付款。",
 up_b="看 e-Filing Record Organizer", bar=["剩余减免", "估计税额"],
 q="常见问题", faq=[
  ["截止日期是什么时候？", "要在 2026 年 12 月 31 日前花的钱才算 YA2026。2027 年 3 月起在 e-Filing 申报。"],
  ["为什么有些减免没有列出？", "这个计算器只包括还能花钱去用的常见减免。首购屋贷款利息、残疾人士减免、哺乳器材和读大专的孩子都没有算进去，完整清单请看 LHDN 网站。"],
  ["EPF 和 SOCSO 有算进去吗？", "有，我们按你的月薪估算：EPF 以 11% 计算，上限 RM4,000；SOCSO 加 EIS 上限 RM350。"],
  ["我填的资料会被保存或传出去吗？", "不会。全部在你自己的浏览器里计算，数字只留在这个分页，不会传给我们。"]],
 note="减免上限在 2026 年 12 月 21 日按 HASiL 的 YA2026 减免清单核对。子上限（疫苗、牙科、身体检查各 RM1,000；技能课程 RM2,000）没有另外检查。结果只是估算，不是税务意见，请向 LHDN 确认。")


def build(page, site, org):
    """Return [(path, html)] for the three languages."""
    js = "".join((HERE / f).read_text(encoding="utf-8") for f in ["calc.js", "tax.js", "tax_ui.js"])
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{site}{PATHS[k]}">' for h, k in
                   [("en-MY", "en"), ("ms-MY", "ms"), ("zh-MY", "zh"), ("x-default", "en")])
    out = []
    for k, t in T.items():
        path = PATHS[k]
        root = "../" * path.count("/")

        def num(name, label, small="", step="0.01", top=""):
            sm = f'<small id="s-{name}">{E(small)}</small>' if small else ""
            d = f' aria-describedby="s-{name}"' if small else ""
            return (f'<div class="f"><label for="{name}">{E(label)}{sm}</label><input id="{name}" name="{name}" type="number" inputmode="decimal" '
                    f'min="0" step="{step}" value="" placeholder="0"{d}{top}></div>')

        def row(o, label, cls="", id_="", small=""):
            sm = f"<small>{E(small)}</small>" if small else ""
            return f'<tr{" class=" + chr(34) + cls + chr(34) if cls else ""}{" id=" + chr(34) + id_ + chr(34) if id_ else ""}><td>{E(label)}{sm}</td><td data-o="{o}"></td></tr>'
        cats = "".join(num(key, f"{name} (RM{lim:,})", hint) for key, (name, hint), lim in zip(KEYS, t["cats"], LIM))
        langs = "".join(f'<a href="{root}{PATHS[j]}" lang="{j}" hreflang="{j}"{" aria-current=" + chr(34) + "page" + chr(34) if j == k else ""}>{calc_pages.NAMES[j]}</a>' for j in PATHS)
        body = f"""<div class="hero">
<div class="crumb"><a href="{root}">{E(t['home'])}</a> › {E(t['crumb'])}</div>
<h1>{E(t['h1'])}</h1>
<p>{E(t['intro'])}</p>
<div class="lg">{langs}</div>
</div></div></header>
<main class="wrap">
<div class="cg">
<form id="calc" novalidate autocomplete="off">
<fieldset><legend>{E(t['inc'])}</legend>
{num("month", t['month'])}
{num("bonus", t['bonus'])}
<div class="f wide"><label for="fam">{E(t['fam'])}</label><select id="fam" name="fam">{"".join(f'<option value="{v}">{E(n)}</option>' for v, n in zip(["single", "spouse", "working"], t['fams']))}</select></div>
<div id="f-kids" hidden>{num("kids", t['kids'], t['kids_s'], step="1", top=' max="20"')}</div>
</fieldset>
<fieldset><legend>{E(t['spent'])}</legend><p class="mini">{E(t['spent_s'])}</p>{cats}</fieldset>
<button type="button" class="btn b4" id="clear">{E(t['clear'])}</button>
</form>
<div>
<div role="status"><p class="warn" id="w-bad" hidden>{E(t['w_bad'])}</p></div>
<section id="result" aria-label="{E(t['res'])}" style="border-bottom:1px solid var(--line)">
<h2>{E(t['res'])}</h2>
<table>
<tbody>{"".join(row("left." + key, name) for key, (name, _) in zip(KEYS, t['cats']))}{row("leftAll", t['r_left'], "sum")}</tbody>
<tbody>{row("total", t['r_total'])}{row("ci", t['r_ci'])}{row("tax", t['r_tax'], "net")}</tbody>
<tbody id="l-save">{row("rate", t['r_rate'])}{row("per100", t['r_save'], "sum")}</tbody>
</table>
<p class="warn" id="w-zero" hidden>{E(t['w_zero'])}</p>
<p class="mini" id="pcb">{E(t['pcb'])}</p>
<div class="act"><button type="button" class="btn b3" id="copy" data-ok="{E(t['ok'])}" data-no="{E(t['no'])}">{E(t['copy'])}</button><a class="btn b1" href="{root}{PROD}">{E(t['up_r'])}</a></div>
<p class="mini" id="copied" role="status"></p>
</section>
</div>
</div>
<div class="up"><div><h2>{E(t['up_h'])}</h2><p>{E(t['up_p'])}</p></div><a class="btn b1" href="{root}{PROD}">{E(t['up_b'])}</a></div>
<p>{E(OT[k][0])} <a href="{root}{calc_pages.PATHS[k]}">{E(OT[k][1])}</a></p>
<section><div class="prose"><h2>{E(t['q'])}</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t['faq'])}</div></section>
<p class="mini prose">{E(t['note'])}</p>
</main>
<div class="bar" aria-hidden="true"><span>{E(t['bar'][1])}<b data-o="tax"></b></span></div>
<script>(()=>{{
{js}}})();</script>"""
        lang = {"en": "en-MY", "ms": "ms-MY", "zh": "zh-MY"}[k]
        schema = {"@context": "https://schema.org", "@graph": [org,
            {"@type": "WebApplication", "name": t["h1"], "url": site + path, "description": t["desc"], "inLanguage": lang,
             "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MYR"}, "publisher": {"@id": site + "#org"}},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]}
        h = page(t["title"], t["desc"], path, body, schema, lang)
        h = h.replace("../../", root) if root != "../../" else h
        h = h.replace("</style>", CSS + "</style>", 1).replace('<meta property="og:type"', alts + '\n<meta property="og:type"', 1)
        for a, b in zip(["All templates", "Free tools", "Custom", "Contact"], t["nav"]):
            h = h.replace(f">{a}</a>", f">{b}</a>", 1)
        out.append((path, h))
    return out
