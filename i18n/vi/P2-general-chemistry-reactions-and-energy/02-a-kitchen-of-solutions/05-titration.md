---
title: Chuẩn độ
source: content/P2-general-chemistry-reactions-and-energy/02-a-kitchen-of-solutions/05-titration.md
source_hash: 3e62c8bf
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhãn trên một chai giấm ghi rằng 100 mL giấm có 5 g acid. Có đúng không? Acid này không có màu. Nó không kết tủa, và cân thì không phân biệt được nó với nước chung quanh. Một thìa chất lỏng này có hơn $10^{21}$ phân tử acetic acid, và người ta nhờ bạn đếm chúng.

Hãy nghĩ đến một rạp chiếu phim tối om. Bạn không đếm được người, nhưng bạn có thể phát vé, mỗi người một chiếc, rồi đếm số vé đã hết. Muốn thế cần hai thứ: một loại vé mà ai cũng lấy đúng một chiếc, và một dấu hiệu cho biết người cuối cùng đã có vé.

## Mỗi hạt một bạn {#sec:sol-one-partner}

Với acid, tấm vé là ion hydroxide. Nó lấy một ion hydrogen của phân tử acid, và hai ion ấy thành nước.

::: reaction rxn:sol-neutralize (Hydroxide đếm acid)
$$
\ce{CH3COOH(aq) + OH-(aq) -> CH3COO-(aq) + H2O(l)}
$$
:::

Hydroxide đến từ một dung dịch sodium hydroxide (natri hiđroxit), $\ce{NaOH}$, đã biết nồng độ. Các ion sodium không tham gia phản ứng. Nhưng trong nước, phần lớn các phân tử acid còn nguyên, như @sec:sol-ask-a-lamp đã cho thấy. Làm sao cách này đếm được tất cả? Hydroxide lấy hydrogen của cả những phân tử còn nguyên. "Yếu" nói về acid khi nó ở một mình trong nước, mà ở đây nó không ở một mình.

Đếm một dung dịch chưa biết bằng một dung dịch đã biết phản ứng với nó thì gọi là [[titration>|chuẩn độ]]. @fig:sol-titration-setup cho thấy các dụng cụ. [Burette]{.idx} là một ống thuỷ tinh dài có vạch chia và có khoá. Bạn đọc thể tích đã chảy ra khỏi nó, và thể tích ấy gọi là [thể tích chuẩn độ]{.idx}. Tất cả những việc này cần một phòng thí nghiệm của nhà trường, vì sodium hydroxide phá huỷ da và mắt. Dành cho căn bếp, mục sau có một cách đếm bằng ánh sáng.

::: figure fig:sol-titration-setup {fig=p2-02-titration-setup width=1}
Dung dịch đã biết ở trong burette, dung dịch chưa biết ở trong bình. Hãy đọc ở điểm thấp nhất của mặt cong, mắt đặt ngang tầm với nó. Nhìn từ trên xuống hay từ dưới lên đều cho số sai.
:::

## Dấu hiệu {#sec:sol-the-sign}

@fig:sol-titration-particles cho thấy một phần nhỏ của bình. Chừng nào còn acid, mỗi ion hydroxide rơi vào đều gặp bạn của mình và biến mất. Khi hai số bằng nhau, mọi phân tử acid đã thành ion acetate. Đó là [điểm tương đương]{.idx}. Ion hydroxide tiếp theo không gặp được ai.

::: figure fig:sol-titration-particles {fig=p2-02-titration-particles width=1 interactive=titration-particles}
Tám phân tử acid, và các ion hydroxide đến từng ion một. Nước không được vẽ. Trên trang web, bạn tự tay thêm ion và chọn số phân tử.
:::

Vậy hydroxide tự do chính là dấu hiệu, và một [[indicator>|chất chỉ thị]] làm cho nó hiện ra. Vài giọt phenolphthalein không có màu khi hydroxide tự do còn hiếm. Nó hoá hồng khi có khoảng $5 \times 10^{-6}$ mol/L hydroxide [@pubchem2026].

Chẳng phải màu hồng sẽ hiện lên từ từ, qua nhiều mililít sao? @fig:sol-titration-drops trả lời cho chai giấm của chúng ta. Burette cho những giọt 0,05 mL. Mỗi giọt có $3 \times 10^{18}$ ion hydroxide, và chừng nào còn acid thì chúng biến mất. Trước điểm tương đương một giọt, hydroxide tự do vẫn thấp hơn mức chất chỉ thị cần đến mười lần. Sau điểm ấy một giọt, nó cao hơn mức cần mười lần. Hai giọt, mà hơn một trăm lần.

::: figure fig:sol-titration-drops {fig=p2-02-titration-drops width=1}
Những giọt cuối cùng, tính cho 5,00 mL giấm trong 50 mL nước, với hằng số acid của acetic acid lấy từ PubChem [@pubchem2026]. Trong dải màu hồng, chất chỉ thị chuyển từ không màu sang hồng. Màu là do vẽ, không phải do đo. Chương 8 có phương trình.
:::

Điểm mà màu không mất đi nữa là [điểm cuối]{.idx}. Đó là chỗ bạn dừng lại, còn điểm tương đương là chỗ bạn nên dừng lại. Với chất chỉ thị này, hai điểm cách nhau chưa đến một giọt. Một chất chỉ thị đổi màu ở nồng độ hydroxide thấp hơn nhiều sẽ bắt bạn dừng quá sớm.

## Từ burette về đến chai giấm {#sec:sol-titre-to-vinegar}

::: derivation der:sol-titration (Thể tích chuẩn độ nói gì) {lean="none: hai lượng chất bằng nhau, và một phép chia"}
Gọi $V_1$ là thể tích dung dịch acid và $c_1$ là nồng độ của nó, tức điều ta muốn biết. Gọi $V_2$ là thể tích chuẩn độ và $c_2$ là nồng độ đã biết của hydroxide. Trong bình có lượng acid $c_1V_1$, và burette đã cho lượng hydroxide $c_2V_2$. Tại điểm tương đương, mỗi phân tử acid đã nhận một ion hydroxide, nên hai lượng bằng nhau:
$$ c_1V_1 = c_2V_2, \qquad c_1 = \frac{c_2V_2}{V_1}. $$ {#eq:sol-titration}
:::

Công thức này có đúng những chữ cái của quy tắc pha loãng, @eq:sol-dilution, mà lại nói điều khác. Ở đó, một dung dịch có hai thể tích và vẫn những phân tử ấy. Ở đây, hai dung dịch với những phân tử khác nhau gặp nhau, và hai lượng bằng nhau vì phản ứng đi một đối một. Với citric acid, chất nhường đi ba ion hydrogen, lượng acid bằng một phần ba lượng hydroxide.

::: example ex:sol-vinegar (Nhãn có đúng không?)
$V_1 = \qty{5.00}{mL}$ giấm cần $V_2 = \qty{41.6}{mL}$ sodium hydroxide có $c_2 = \qty{0.100}{mol/L}$. Acetic acid có $M = \qty{60.05}{g/mol}$. Khi đó
$$ c_1 = \qty{0.100}{mol/L} \times \frac{\qty{41.6}{mL}}{\qty{5.00}{mL}} = \qty{0.832}{mol/L}. $$
Trong $V = \qty{0.100}{L}$ giấm, khối lượng acid là
$$ m = c_1VM = \qty{5.00}{g}. $$
Với chai này thì nhãn ghi đúng. Đây là các con số của một chai giấm tưởng tượng, và chai của bạn sẽ khác.
:::

@fig:sol-titre-chain cho thấy cả con đường trên một dòng. Chỉ có bước ở giữa là có hoá học. Các bước còn lại là định nghĩa nồng độ, dùng ba lần, và một khối lượng mol.

::: figure fig:sol-titre-chain {fig=p2-02-titre-chain width=1}
Từ con số đọc trên burette đến nhãn của chai giấm. Màu tím là phần của hydroxide. Màu nâu là điều suy ra về acid.
:::

Thế còn 50 mL nước đã vào bình cùng với giấm? Trong phép tính không có nó, và trông như thể ta đã quên. Không phải vậy. Nước làm acid loãng ra, nhưng nó không đem đến phân tử acid nào và cũng không lấy đi phân tử nào. Burette đếm số phân tử, không đếm nồng độ. Đang làm giữa chừng, bạn cứ tráng thành bình bằng bao nhiêu nước tinh khiết cũng được.

::: pitfall pit:sol-rinse-the-burette (Dụng cụ nào được phép ướt?)
Bình có thể ướt nước. Burette thì không. Nước trong burette làm dung dịch đã biết loãng đi, bạn phải dùng nhiều hơn, và giấm có vẻ nhiều acid hơn thật. Hãy tráng burette bằng chính dung dịch sodium hydroxide.
:::

## Hãy làm năm lần {#sec:sol-five-times}

Một thể tích chuẩn độ là một con số, và bạn không biết nó tốt đến đâu. @fig:sol-titration-error có năm con số, do máy tính tạo ra. Chúng tôi chọn độ tản mát 0,07 mL, hơn một giọt một chút, và năm con số rút ra được có độ lệch chuẩn 0,057 mL. Trung bình của chúng là 41,62 mL. Trung bình của năm lần tốt hơn một lần là $\sqrt{5}$ lần, nên sai số chuẩn của nó là $0{,}057/\sqrt{5} = 0{,}025$ mL.

::: figure fig:sol-titration-error {fig=p2-02-titration-error width=1}
(a) Năm thể tích chuẩn độ mô phỏng, trung bình của chúng, và một sai số chuẩn ở mỗi bên. (b) Cùng một sai số 0,05 mL, tính theo tỉ lệ với từng thể tích.
:::

Như vậy là 0,06 phần trăm, tốt đến mức khó tin. Lặp lại chỉ làm sai số nhỏ đi khi nó thay đổi từ lần này sang lần khác. Một chiếc pipette lần nào cũng cho dư 0,05 mL thì làm cả năm kết quả sai theo cùng một kiểu, và giá trị trung bình che giấu điều đó. Hãy nhìn phần (b): thể tích nhỏ là chỗ yếu. Sai số 0,05 mL là một phần mười phần trăm của thể tích chuẩn độ, nhưng là trọn một phần trăm của lượng giấm. Vì thế các phòng thí nghiệm pha loãng giấm mười lần trong bình định mức trước, rồi mới lấy 25 mL.

Còn hai điều nữa có thể sai, và màu không báo cho bạn biết. Hydroxide đếm mọi acid có trong bình. Nếu ai đó đã cho một ít citric acid vào giấm, thì thể tích chuẩn độ tính luôn cả nó, và bạn báo cáo nó như là acetic acid. Và dung dịch đã biết không giữ mãi con số của mình. Sodium hydroxide hút carbon dioxide từ không khí, nên một chai để lâu có ít hydroxide hơn nhãn ghi. Trước khi làm việc nghiêm túc, người ta chuẩn độ nó với một acid rắn đã cân. Tập A1 bắt đầu từ đó.

::: check chk:titration
1. Bạn dùng 10,00 mL giấm thay vì 5,00 mL. Thể tích chuẩn độ thay đổi thế nào, và kết quả thay đổi thế nào?
2. Bạn cho quá tay, và bình có màu hồng đậm. Kết quả sẽ quá cao hay quá thấp?
3. Khi mới đi được nửa đường, trong bình có những hạt nào? Hãy kể bốn loại, không kể chất chỉ thị.
4. 20,0 mL sulfuric acid (axit sunfuric), $\ce{H2SO4}$, cần 30,0 mL sodium hydroxide \qty{0.100}{mol/L}, và mỗi phân tử nhường đi hai ion hydrogen. Nồng độ của acid là bao nhiêu?
5. Một người bạn để yên sau điểm cuối, và vài phút sau màu hồng biến mất. Cái gì đã vào bình?
:::
