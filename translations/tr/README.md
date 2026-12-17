# Everyday Claude (Türkçe)

> Bu, [Everyday Claude](../../README.md) projesinin Türkçe çevirisidir. Skill'ler İngilizce yazılmıştır ama sen Türkçe yazınca Claude Türkçe cevap verir.

**Ülke ülke, gerçek hayattaki resmi işler için test edilmiş Claude skill'leri. Türkiye için dilekçe, tüketici şikâyeti ve kiracı yazısı skill'leri hazır, yanında kod bilmeyenler için sade Türkçe rehberler var.**

🌐 **[Web sitesi (Türkçe)](https://potatohh.github.io/everyday-claude/tr/)** · 🗺️ [Ülke tablosu](../../README.md#countries)

> **Bilgi verir, hukuki tavsiye değildir.** Skill'ler adımları anlamana ve dilekçeni ya da mektubunu hazırlamana yardım eder; avukatın ya da ücretsiz hukuk yardımının yerini tutmaz. Kanunlar ve tutarlar değişir: her skill'in sonunda resmî kaynakları var, sana uyan süreyi oradan kontrol et. Bu konuları iş olarak biliyorsan (avukat, hukuk öğrencisi, tüketici derneği) ya da süreci yaşadıysan: [bir skill'i incele](../../REVIEWING.md), adınla teşekkür edelim.

Yazılımcı değil misin? Sorun değil. Bu repo, Claude'u resmi işlerinde ve günlük işlerinde kullanmak isteyen herkes için.

## Türkiye için: dilekçe skill'i

Türkiye'ye özel üç skill var. Her biri doğru yolu, yasal süreleri ve nereye başvurulacağını söyler:

| Skill | Ne işe yarar | İndir |
| --- | --- | --- |
| **Dilekçe** | Belediye, okul, üniversite, SGK, vergi dairesi, muhtarlık. Trafik cezası gibi dilekçeyle olmayan işlerde doğru yolu gösterir | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-official-petition.zip) |
| **Tüketici şikâyeti** | Bozuk ürün, kötü hizmet: satıcıya yazı, Tüketici Hakem Heyeti başvurusu, yıllık parasal sınır, itiraz süresi | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-consumer-complaint.zip) |
| **Kiracı yazısı** | Depozitoyu geri almak ya da tamir yaptırmak: yazılı talep, ihtarname, banka ve 3 ay kuralı, zorunlu arabuluculuk | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-tenant-letter.zip) |

Bu üç skill'i Türkiye'de henüz bir avukat incelemedi. Bir hata görürsen [bildir ya da incele](../../REVIEWING.md).

**Almanya'da mı oturuyorsun?** 🇩🇪 Mektupları Almanca yazan, sana Türkçe açıklayan 4 skill:

- [germany-tenant-letter](../../skills/germany-tenant-letter/SKILL.md): *Kaution* (depozito) iadesi ve tamir talebi. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-tenant-letter.zip)
- [germany-benefits-objection](../../skills/germany-benefits-objection/SKILL.md): Jobcenter, Kindergeld, Elterngeld kararlarına itiraz (*Widerspruch*), 1 aylık süre. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-benefits-objection.zip)
- [germany-immigration-office](../../skills/germany-immigration-office/SKILL.md): oturma izni bitiyor ama randevu yok; zamanında yazılı başvuru, *Fiktionsbescheinigung*. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-immigration-office.zip)
- [germany-broadcast-fee](../../skills/germany-broadcast-fee/SKILL.md): GEZ (*Rundfunkbeitrag*) muafiyeti, 3 yıla kadar geriye; haciz yazısı gelince ne yapılır. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-broadcast-fee.zip)

Henüz Almanya'da yaşayan biri tarafından kontrol edilmedi: dener ve hata bulursan [bize yaz](https://github.com/Potatohh/everyday-claude/discussions/categories/q-a).

**ABD'de mi oturuyorsun?** 🇺🇸 Mektupları İngilizce yazan, sana Türkçe açıklayan 5 skill:

- [us-tenant-letter](../../skills/us-tenant-letter/SKILL.md): depozito (*security deposit*) iadesi ve tamir talebi; 8 eyaletin kuralları. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-tenant-letter.zip)
- [us-debt-credit-letter](../../skills/us-debt-credit-letter/SKILL.md): borç tahsilat şirketine itiraz, kredi raporu hatası düzeltme. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-debt-credit-letter.zip)
- [us-health-insurance-appeal](../../skills/us-health-insurance-appeal/SKILL.md): sağlık sigortası reddine itiraz (acil itiraz, iç itiraz, bağımsız dış inceleme, doktor mektubu). [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-health-insurance-appeal.zip)
- [us-unemployment-appeal](../../skills/us-unemployment-appeal/SKILL.md): işsizlik maaşı (unemployment) reddine veya geri ödeme talebine itiraz, telefonla duruşmaya hazırlık. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-unemployment-appeal.zip)
- [us-billing-dispute](../../skills/us-billing-dispute/SKILL.md): kredi kartı veya banka hesabındaki haksız çekime itiraz, iade mektubu, çalıntı kart ve dolandırıcılık. [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-billing-dispute.zip)

Nasıl yükleneceği: [rehber 8](rehberler/08-skill-uygulamada.md) (2 dakika; Anthropic'e göre ücretsiz planda da çalışır, bizim testimiz Pro planla yapıldı; Aralık 2026'da yükleme yeri **Keşfet → Eklentileriniz → Ekle** idi). Kurmadan denemek için: skill adına tıkla → **Raw** → tamamını kopyala → Claude'a yapıştır, altına isteğini yaz.

## Yurt dışında mı yaşıyorsun?

Almanya'da *Kündigung*, Hollanda'da belediye başvurusu, İngiltere'de council'a mektup… O ülkenin evrak işlerini zor yoldan öğrendiysen, bunu bir skill'e dönüştür, sonraki kişi ilk seferde doğru yapsın. Kanun maddelerini bilmen gerekmez: bildiklerini 15 dakikada anlat, kaynakları birlikte bulalım. Ya da skill'i yaklaşık bir saatte kendin yaz. Kod yok. Biz test ederiz, adın [ülke tablosuna](../../README.md#countries) yazılır. Adım adım: [ADD-YOUR-COUNTRY.md (İngilizce)](../../ADD-YOUR-COUNTRY.md). Takılırsan [Discussions](https://github.com/Potatohh/everyday-claude/discussions/categories/q-a)'a Türkçe yaz.

🗳️ **Sırada hangi ülke olsun?** [Ankette oy ver](https://github.com/Potatohh/everyday-claude/discussions/24) (ücretsiz GitHub hesabıyla tek tık); ülken listede yoksa yorum olarak yaz.

> English: Turkish version of Everyday Claude: tested Claude skills for real-life paperwork, country by country, plus plain-language guides for non-programmers. Contributions welcome — see [KATKI.md](KATKI.md).

---

## İçindekiler

- [Türkiye için: dilekçe skill'i](#türkiye-için-dilekçe-skilli)
- [Yurt dışında mı yaşıyorsun?](#yurt-dışında-mı-yaşıyorsun)
- [Rehberler](#rehberler)
- [Hazır skill'ler](#hazır-skilller)
- [Skill'leri tek komutla kur](#skillleri-tek-komutla-kur)
- [Başka yapay zekâ araçlarında kullan](#başka-yapay-zekâ-araçlarında-kullan)
- [Bu projeyi neden yaptım](#bu-projeyi-neden-yaptım)
- [Katkıda bulun](#katkıda-bulun)

## Rehberler

Hepsine yeni misin? **[Buradan başla](rehberler/00-buradan-basla.md)** rehberiyle başla.

| # | Rehber | Ne öğreneceksin |
| --- | --- | --- |
| 0 | **[Buradan başla: ilk 15 dakikan](rehberler/00-buradan-basla.md)** | Claude Code'a ihtiyacın var mı? Kurulum, deneme klasörü, üç güvenli ilk görev |
| 1 | [Claude Code nedir, ne işe yarar?](rehberler/01-claude-code-nedir.md) | Claude ile Claude Code farkı, kimler için uygun |
| 2 | [Eklenti (plugin) kurma](rehberler/02-eklenti-kurma.md) | Hazır eklentileri bulma, kurma, kaldırma |
| 3 | [MCP nedir? Gereksizleri nasıl temizlerim?](rehberler/03-mcp-nedir.md) | MCP sunucularını listeleme ve kaldırma |
| 4 | [Token tasarrufu](rehberler/04-token-tasarrufu.md) | Effort seviyesi, UltraCode, limitini korumak |
| 5 | [Güvenlik: Ayarlarını kontrol et](rehberler/05-guvenlik.md) | Üçüncü taraf "bedava Claude" proxy'lerinin riskleri |
| 6 | [Skill nedir, nasıl yazılır?](rehberler/06-skill-nedir.md) | Kod bilmeden kendi skill'ini yazmak |
| 7 | [Terimler sözlüğü](rehberler/07-sozluk.md) | Token, MCP, prompt, repo... sade Türkçe karşılıkları |
| 8 | [Skill'leri Claude uygulamasında kullanmak](rehberler/08-skill-uygulamada.md) | ZIP'i indir, yükle: Claude Code gerekmez |
| 9 | [Gizlilik: Claude'a neyi verirsin, neyi vermezsin](rehberler/09-gizlilik.md) | Asla yapıştırılmayacaklar, yer tutucular, önemli gizlilik ayarları |
| 10 | [Uzun bir PDF'i ya da belgeyi özetletmek](rehberler/10-pdf-ozetleme.md) | Dosyayı sürükle, hazır isteği yapıştır: ücretsiz planda çalışır |
| 11 | [Skill'leri başka yapay zekâ araçlarında kullanmak](../../guides/11-use-with-other-ai-tools.md) (İngilizce) | Codex, OpenCode, ZCode, Gemini, Copilot…: kurma, güncelleme, kaldırma |

## Hazır skill'ler

Skill, Claude'a belirli bir işi nasıl yapacağını anlatan bir talimat dosyasıdır. Kurduktan sonra Claude, ilgili bir istek geldiğinde onu kendiliğinden kullanır.

| Skill | Ne yapar |
| --- | --- |
| [turkey-official-petition](../../skills/turkey-official-petition/SKILL.md) | Türkiye'deki kamu kurumlarına (belediye, okul, SGK, vergi dairesi, muhtarlık) doğru formatta dilekçe yazar. Şirketlere ve işverenlere yazılanlar dilekçe değildir: onlar için formal-letter |
| [formal-letter](../../skills/formal-letter/SKILL.md) | Şirkete, ev sahibine, okula şikâyet, iade, tamir ve itiraz mektubu yazar; cevap gelmezse ne yapacağını söyler |
| [professional-email](../../skills/professional-email/SKILL.md) | Kısa notlarından kibar ve net bir iş e-postası çıkarır |
| [resume-builder](../../skills/resume-builder/SKILL.md) | İlana göre CV ve ön yazı hazırlar; Türkiye dahil farklı ülkelerin CV alışkanlıklarını bilir |
| [plain-language](../../skills/plain-language/SKILL.md) | Karmaşık resmî/teknik metni herkesin anlayacağı dile çevirir |
| [meeting-notes](../../skills/meeting-notes/SKILL.md) | Dağınık toplantı notlarını karar ve görev listesine çevirir |

## Skill'leri tek komutla kur

Claude Code içinde şu iki komutu yaz:

```
/plugin marketplace add Potatohh/everyday-claude
/plugin install everyday-skills@everyday-skills
```

**Claude uygulamasını (claude.ai ya da masaüstü) mı kullanıyorsun?** Claude Code gerekmez: skill'i ZIP olarak indir ve ayarlardan yükle. Adım adım: [Skill'leri Claude uygulamasında kullanmak](rehberler/08-skill-uygulamada.md).

## Başka yapay zekâ araçlarında kullan

Skill'ler açık [Agent Skills](https://agentskills.io) biçiminde düz metin dosyaları. Bu yüzden Claude dışındaki birçok araç da aynı dosyaları okuyabiliyor: OpenAI Codex, OpenCode, ZCode, Antigravity CLI, Gemini CLI, Qwen Code, GitHub Copilot, Cursor / Grok Build ve diğerleri. Çoğunda kurulum, skill klasörlerini ana klasöründeki ortak `.agents/skills` klasörüne kopyalamaktan ibaret.

- **Bizim test ettiklerimiz (16–17 Aralık 2026, komut satırı sürümleri):** her araca her skill için bir istek, toplam 17 istek verdik. Antigravity, Amp, Copilot, Kiro ve Codex 17 isteğin 17'sinde doğru skill'i kendisi seçti; Grok Build, ücretsiz sınırı dolmadan çalışan 13 isteğin 13'ünde; OpenCode ve Goose 17'de 15, Cline 17'de 9 seçti, kalanlar adıyla istenince çalıştı. Değerlendirilen cevapların hiçbiri açtığı skill'i tamamen görmezden gelmedi; çoğu bazı kuralları atladı, bazıları bir kuralı ya da günü yanlış yazdı. Qwen Code da doğru skill'leri seçti, ama 7 cevap bir API hatasıyla yarım kaldı ve ilgisiz istek kontrolü yapılamadı; bu yüzden henüz doğrulanmış sayılmıyor. Her istek bir kez çalıştırıldı ve projenin yapay zekâ asistanı tarafından değerlendirildi, bağımsız biri tarafından değil. [Test kaydı](../../evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026) (İngilizce)
- **Codex:** 17 isteğin 17'sinde doğru skill'i kendisi açtı, ilgisiz istekte hiçbirini açmadı. Test, Codex'in Windows'taki deneme (ön sürüm) CLI'ı ile yapıldı. İlk denemedeki dosya okuma hatası büyük olasılıkla bizim test düzenimizden kaynaklanıyordu ([test kaydı](../../evals/runs/2026-12-16-other-tools-compat.md#codex-cli-17-skill-run-17-december-2026), İngilizce).
- **Diğerleri:** resmî belgelerine göre aynı biçimi okuyorlar ama **kullanımları henüz doğrulanmadı**.

Adım adım kurulum, güncelleme ve kaldırma (Windows, Mac, Linux; tek skill ya da hepsi): [Başka yapay zekâ araçlarında kullanmak](../../guides/11-use-with-other-ai-tools.md) (İngilizce). Tüm araçların durumu ve belge bağlantıları: [uyumluluk tablosu](../../README.md#use-with-other-ai-tools) (İngilizce). Bu araçlardan birini kullanıyorsan bir skill'i dene ve [sonucu bildir](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml). Yaklaşık 10 dakika sürer, kod gerekmez.

## Bu projeyi neden yaptım

Bütün günüm yapay zekâyla konuşarak geçiyor; zorunlu işlerimi yaparken bile telefondan ona danışıyorum. Bu yüzden ona ne zaman güvenilip ne zaman güvenilmeyeceğini iyi biliyorum.

Bu projeyi, yapay zekâyla bu kadar iç içe olmayan insanlar için yapıyorum: belli bir yaşa gelmiş, mesleği olan, Claude'dan yardım isteyen ama "acaba bu bilgi doğru mu?" diye içine kurt düşen kişiler. İstiyorum ki rahat rahat çalışabilsinler ve Claude'un söylediğini nereden kontrol edeceklerini bilsinler.

Yazılımcı değilim; projeyi Claude Code'la birlikte yürütüyorum. Test edilmemiş hiçbir şeye güvenmiyorum, bu yüzden her skill yayınlanmadan önce test ediliyor.

## Katkıda bulun

Bu proje topluluğun katkısıyla büyüyor. **Kod bilmen gerekmiyor.** En değerli katkı [bir ülke eklemek](../../ADD-YOUR-COUNTRY.md); daha küçük işler de var: yazım hatası düzeltmek, sözlüğe terim eklemek, Türkçe rehberleri okuyup düzeltmek.

- GitHub'ı hiç kullanmadın mı? [İlk pull request'in 5 dakikada, sadece tarayıcıdan](KATKI.md)
- Nasıl katkı yapılır: [KATKI.md](KATKI.md)
- Başlamak için kolay görevler: [TASKS.md](../../TASKS.md)

**Bir sorun mu var, takıldın mı?** [Discussions → Q&A](https://github.com/Potatohh/everyday-claude/discussions/categories/q-a) bölümünde sor. Türkçe sorabilirsin; hiçbir soru "basit" değil.

## Lisans

[MIT](../../LICENSE). İstediğin gibi kullan, paylaş, değiştir.

Bu proje Anthropic ile bağlantılı değildir; bağımsız bir topluluk projesidir.
