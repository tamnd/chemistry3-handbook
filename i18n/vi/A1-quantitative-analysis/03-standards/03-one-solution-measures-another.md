---
title: Dung dịch này đo dung dịch kia
source: content/A1-quantitative-analysis/03-standards/03-one-solution-measures-another.md
source_hash: b656b0ba
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã có một chất rắn đứng yên. Ở mục này, nó nói cho một cái chai biết con số của mình. Bạn sẽ làm việc đó bằng bút chì. Các con số do chúng tôi đặt ra, nhưng một sinh viên cẩn thận sẽ có được những con số như thế.

## Từ khối lượng đến nồng độ {#sec:std-by-mass}

::: definition def:std-standardisation (Chuẩn hoá) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Chuẩn hoá** là đo nồng độ của một dung dịch so với một chất chuẩn, kèm độ không đảm bảo đo và ngày tháng của nó.
:::

Một phần muối phthalate nằm hoà tan trong bình, với một giọt chất chỉ thị. Base chảy từ burette vào cho đến khi màu thay đổi và ở lại. Khi đó đã có bao nhiêu muối thì có bấy nhiêu hydroxide, một đổi một (@eq:sol-titration). @fig:std-path cho thấy đường đi của các đơn vị, và ví dụ đầu tiên đi theo nó.

::: figure fig:std-path {fig=a1-03-from-gram-to-mole-per-litre width=1}
Từ khối lượng đến nồng độ trong ba bước. Phương trình của phản ứng đứng ở giữa: một hydroxide cho một proton.
:::

::: example ex:std-khp (Điều mà muối nói cho cái chai)
Phần muối có khối lượng 0,5105 g, và base cần 24,87 mL. Khối lượng mol là 204,22 g/mol.

$$ n = \frac{\qty{0.5105}{g}}{\qty{204.22}{g/mol}} = \qty{2.4998}{mmol}, \qquad c = \frac{\qty{2.4998}{mmol}}{\qty{24.87}{mL}} = \qty{0.10051}{mol/L}. $$

Nếu trên chai ghi "0,1000 mol/L" thì mỗi kết quả của nó đã sai nửa phần trăm.
:::

Con số này đã sẵn sàng cho cái nhãn chưa? Chưa. Nó còn thiếu hai lần hiệu chính và một độ không đảm bảo đo.

## Không khí nâng muối lên {#sec:std-buoyancy}

Cân được chỉnh bằng những quả cân thép. Muối nhẹ hơn thép, nên cùng một khối lượng thì muối chiếm nhiều chỗ hơn, và không khí nâng nó lên nhiều hơn một chút. Cái cân chỉ quá ít. Tập F2 có định luật cho chuyện này (@law:wei-buoyancy).

::: example ex:std-buoyancy (Một thứ nhỏ bên cạnh một thứ nhỏ hơn)
Không khí có khối lượng riêng 0,0012 g/mL, thép có 8,0 g/mL, và phthalate có 1,636 g/mL [@wikipediakhp2026]. Khối lượng thật lớn hơn khối lượng cân chỉ theo hệ số

$$ 1 + \qty{0.0012}{} \times \left( \frac{1}{\qty{1.636}{}} - \frac{1}{\qty{8.0}{}} \right) = \qty{1.00058}{} . $$

Vậy có 0,5108 g muối chứ không phải 0,5105 g. 0,058 phần trăm có đáng một dòng không? Nó gần gấp tám lần độ không đảm bảo đo mà tờ giấy của muối cho, tức 0,0076 phần trăm. Ai trả tiền cho một thứ muối như thế mà quên không khí thì đã ném tiền đi. Còn với một loại giấm chỉ cần đúng đến 1 phần trăm thì hãy quên không khí đi và ngủ cho ngon.
:::

Lần hiệu chính thứ hai là độ tinh khiết, 0,999934. Với cả hai, lượng chất là $0{,}51080 \times 0{,}999934/204{,}22$, tức 2,5010 mmol, và nồng độ là $2{,}5010/24{,}87 = 0{,}10056$ mol/L.

## Ba lần đo và bốn nỗi ngờ {#sec:std-budget}

Không ai tin vào một lần đo. @fig:std-three-runs có ba lần, với những phần muối khác nhau.

| Lần đo | Khối lượng cân chỉ, g | Thể tích, mL | $c$ với cả hai lần hiệu chính, mol/L |
| --- | --- | --- | --- |
| 1 | 0,5105 | 24,87 | 0,10056 |
| 2 | 0,5212 | 25,41 | 0,10049 |
| 3 | 0,4987 | 24,28 | 0,10063 |

::: figure fig:std-three-runs {fig=a1-03-three-runs width=1}
Ba lần chuẩn hoá của một cái chai, mỗi lần có một độ không đảm bảo đo chuẩn về hai phía, và trung bình với độ không đảm bảo đo của riêng nó. Đường nét đứt là điều mà nhãn đã nói trước đó. Các con số do chúng tôi đặt ra.
:::

Các phần muối không bằng nhau, và thế là tốt. Nếu lần nào người ta cũng mắc cùng một lỗi, ví dụ thừa một giọt, thì những phần bằng nhau giấu nó đi, còn những phần không bằng nhau có thể cho thấy nó.

Trung bình là 0,10056 mol/L, và ba kết quả rải ra 0,07 phần trăm. Nó chắc đến đâu? Ta tìm từng nỗi ngờ một, như ở Tập F3. Với một lần đo thì chúng là:

| Nguyên nhân | Lớn bao nhiêu | Tương đối | Phần trong tổng bình phương |
| --- | --- | --- | --- |
| khối lượng, cân lấy hiệu | 0,15 mg của 511 mg | 0,029 % | 4 % |
| độ tinh khiết trên giấy | 0,0076 % với hệ số 2,04 | 0,004 % | 0,1 % |
| burette | 0,029 mL của 24,87 mL | 0,116 % | 65 % |
| điểm cuối | 0,02 mL của 24,87 mL | 0,080 % | 31 % |
| tất cả cộng lại | | 0,144 % | 100 % |

Con số của burette đến từ nhà sản xuất. Một burette 50 mL được phép sai 0,05 mL [@hughes1959], và không ai nói sai ở chỗ nào trong khoảng ấy. Vì vậy ta chia cho $\sqrt{3}$ (@eq:bud-flat). @fig:std-shares vẽ bốn phần ấy.

::: figure fig:std-shares {fig=a1-03-which-bar-wins width=1}
Ai gây ra nỗi ngờ của một lần đo? Mỗi thanh là phần trong tổng bình phương. Muối và tờ giấy của nó hầu như không đáng kể, và burette thắng.
:::

Đo ba lần có giúp gì không? Với điểm cuối và khối lượng thì có. Chúng khác nhau từ lần này sang lần khác, và trung bình của ba lần có độ phân tán $0{,}07/\sqrt{3} = 0{,}04$ phần trăm. Nhưng cả ba lần đều dùng cùng một burette, với cùng những vạch sai ấy. Phần này không nhỏ đi. Cộng lại, trung bình có $\sqrt{0{,}04^2 + 0{,}116^2} = 0{,}12$ phần trăm. Vậy nhãn ghi

$$ c = \qty{0.10056}{} \pm \qty{0.00012}{} \text{ mol/L.} $$ {#eq:std-label}

Ở đây ± nghĩa là một độ không đảm bảo đo chuẩn, như mọi chỗ trong tập này. Đây là một con số tốt, và nó đi từ đây đến Chương 13. Nếu bạn muốn một con số tốt hơn thì đã rõ phải bắt đầu từ đâu.

## Bỏ burette ra ngoài {#sec:std-leave-out}

Burette làm gì? Nó biến một chất lỏng thành một con số. Cái cân làm việc đó tốt hơn. Có những phòng thí nghiệm cho base vào một cái lọ nhỏ có vòi và cân lọ trước và sau (@fig:std-by-mass). Đó là chuẩn độ theo khối lượng.

::: figure fig:std-by-mass {fig=a1-03-by-volume-by-mass width=1}
Cùng một lần chuẩn hoá, đọc trên burette và đọc trên cân. Nỗi ngờ của số đọc giảm từ 0,116 phần trăm xuống dưới 0,01 phần trăm.
:::

Ở lần đo đầu tiên của ta, cái lọ nhẹ đi 24,92 g, đã hiệu chính theo không khí. Vậy một kilôgam dung dịch chứa $2{,}5010/24{,}92 = 0{,}10036$ mol base. Đơn vị là mol trên kilôgam dung dịch. Bù lại, con số này không quan tâm phòng ấm đến đâu, vì khối lượng không nở ra vào mùa hè. Một lít thì có.

Nỗi ngờ của 25 g trên một cái cân tốt nằm xa dưới 0,01 phần trăm. Còn lại điểm cuối, với 0,08 phần trăm, và tổng cộng giảm từ 0,14 xuống 0,09 phần trăm. Bây giờ giọt chất lỏng là mắt xích yếu nhất, và có thể làm nó nhỏ hơn: gần đến điểm cuối, người ta cho rơi nửa giọt hoặc một phần tư giọt. Cứ như thế, nỗi ngờ chuyển từ chỗ này sang chỗ khác, và lần nào bạn cũng đi theo nó.

## Một chất chuẩn cho electron {#sec:std-dichromate}

Những bước ấy vẫn dùng được khi phản ứng chuyển electron chứ không chuyển proton. Potassium dichromate giải phóng iodine từ iodide, và thiosulfate lấy iodine lại:

$$ \ce{Cr2O7^2- + 6 I- + 14 H+ -> 2 Cr^3+ + 3 I2 + 7 H2O} $$

$$ \ce{I2 + 2 S2O3^2- -> 2 I- + S4O6^2-} $$

Một dichromate lấy sáu electron. Vậy nó tạo ra ba phân tử iodine, và chúng cần sáu thiosulfate.

::: example ex:std-dichromate (Sáu cho một)
0,2452 g dichromate với 294,18 g/mol là 0,8335 mmol. Chúng cần $6 \times 0{,}8335 = 5{,}001$ mmol thiosulfate. Nếu đã cần 50,12 mL dung dịch thì nồng độ của nó là 0,09978 mol/L.

Bây giờ hãy đọc tờ giấy của muối, SRM 136f. Nó hứa con số của mình cho những phần mẫu từ 250 mg trở lên [@srm136f]. Phần của chúng ta có 245 mg! Phép tính thì đúng, nhưng một nhà hoá học cẩn thận sẽ cân nhiều hơn một chút, hoặc ghi vào trang giấy rằng mình đã ra ngoài lời hứa của tờ giấy 5 mg.
:::

## Cái chai gặp không khí {#sec:std-carbon-dioxide}

Nhãn đã viết xong, và cái chai trở về giá. Không khí cũng đến thăm nó. Carbon dioxide từ không khí tan vào base, và

$$ \ce{CO2 + 2 OH- -> CO3^2- + H2O} . $$

Hai ion hydroxide mất đi, và có một ion carbonate (@fig:std-base-meets-air). Cái chai có yếu đi không? Còn tuỳ ai hỏi.

::: figure fig:std-base-meets-air {fig=a1-03-base-meets-air width=1}
Một phân tử carbon dioxide đi vào. Hai ion hydroxide trở thành một ion carbonate. Carbonate vẫn lấy được hai proton, nhưng nó lấy chúng ở hai giá trị pH khác nhau.
:::

Một ion carbonate lấy được hai proton. Nó lấy proton thứ nhất ở gần pH 10, và proton thứ hai ở gần pH 6. Một chất chỉ thị đổi màu ở gần pH 8,3 dừng phép chuẩn độ ở giữa hai chỗ ấy. Nó thấy một proton cho mỗi carbonate, và với nó thì hydroxide kia đã mất. Một chất chỉ thị đổi màu ở gần pH 4 thì đợi cho đến khi cả hai proton đã vào. Nó thấy hai, đúng bằng số proton mà hai ion hydroxide đáng lẽ đã lấy.

::: example ex:std-soda-from-the-air (Một base, hai câu trả lời)
Một phần base có 25,0 mmol hydroxide. Trong lúc để đó, 0,5 mmol carbon dioxide đã vào. Bây giờ nó có $25{,}0 - 2 \times 0{,}5 = 24{,}0$ mmol hydroxide và 0,5 mmol carbonate.

- Đến pH 8,3 nó lấy $24{,}0 + 0{,}5 = 24{,}5$ mmol proton. Đó là 98 phần trăm.
- Đến pH 4 nó lấy $24{,}0 + 2 \times 0{,}5 = 25{,}0$ mmol. Đó là 100 phần trăm, như ngày đầu tiên.
:::

Vậy với chất chỉ thị ở pH 8,3, base mất đúng bằng lượng carbon dioxide đã vào. @fig:std-two-answers vẽ điều đó.

::: figure fig:std-two-answers {fig=a1-03-one-base-two-answers width=1}
Hai chất chỉ thị nói gì về 25 mmol base đã hút carbon dioxide. Chất này đi xuống, còn chất kia không nhận ra gì cả.
:::

Chất nào đúng? Cả hai. Chúng trả lời hai câu hỏi. Sai số chỉ đến khi có người hỏi bằng chất chỉ thị này rồi dùng câu trả lời với chất chỉ thị kia. Lời khuyên của Harvey thì đơn giản: hãy kết thúc phép chuẩn hoá ở cùng pH với phép phân tích, khi đó sai số có mặt ở cả hai và triệt tiêu nhau [@harveyac21]. Viên thuốc ở trang đầu và muối phthalate của chúng ta đều kết thúc ở gần pH 8 đến 9, nên chúng hợp với nhau.

Việc đó mất bao lâu? Tuỳ cái chai. Ở @fig:std-age, một cái chai có một lít base của chúng ta đứng không đậy nút. Khí phải khuếch tán xuống qua cổ chai. Với cổ rộng 2 cm và dài 5 cm thì mỗi ngày là 0,15 mmol, nếu mọi thứ xuống đến nơi đều bị lấy hết. Sau một tháng, hai câu trả lời cách nhau 4,5 phần trăm. Một cái chai đậy kín thì cần lâu hơn nhiều, và các phòng thí nghiệm cho không khí đi vào qua một cái ống có thứ bột giữ carbon dioxide lại.

::: figure fig:std-age {fig=a1-03-age-of-a-base interactive=age-of-a-base width=1}
Một lít base trong chai để hở, và điều mà hai chất chỉ thị nói mỗi ngày. Tính cho không khí đứng yên có 425 ppm carbon dioxide. Gió lùa làm cho nhanh hơn. Trong bản web, bạn dịch được số ngày và cỡ của chai.
:::

::: check chk:std-old-bottle
Có người thấy một cái chai để hở với một lít base. Nó thuộc loại ở @fig:std-check-old, và nhãn ghi 0,1006 mol/L. Hôm nay, với chất chỉ thị cho pH 8,3, nó có 0,0991 mol/L, và với chất chỉ thị cho pH 4, nó có 0,1006 mol/L.

1. Bao nhiêu carbon dioxide đã vào?
2. Nó đã để hở khoảng bao nhiêu ngày?
3. Bạn có tìm ra được điều đó với chỉ một trong hai chất chỉ thị không?
:::

::: figure fig:std-check-old {fig=a1-03-check-old-bottle width=1}
Cho phần tự kiểm tra. Hai câu trả lời của một lít base, theo từng ngày, tính bằng mol/L.
:::
