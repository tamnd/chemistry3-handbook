---
title: Thu electron
source: content/B2-metabolism-and-bioenergetics/05-glycolysis/04-collect-electrons.md
source_hash: 9a4b1cbe
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ năm 1905 đến năm 1911, Arthur Harden và William Young làm việc với dịch ép ra từ nấm men. Trong đó không có tế bào sống nào, vậy mà nó vẫn làm ra khí từ đường. Khí thoát ra nhanh, rồi chậm lại. Họ thêm một ít phosphate, và khí lại thoát ra nhanh [@wikipediaglycolysis2026]. Một thứ muối bình thường quyết định đường cho ra bao nhiêu khí. *Phosphate ấy đi đâu?*

Trong dịch ép, họ tìm thấy một phân tử đường có hai nhóm phosphate. Nhiều năm liền nó mang tên họ. Đó là fructose 1,6-bisphosphate, chất bạn đã biết từ nhát cắt. Nhưng phosphate giữ cho con đường chạy tiếp thì gắn vào ở một chỗ khác. Đó là bước 6.

## Một nguyên tử lưu huỳnh giữ lấy carbon {#sec:gly-sulfur}

Một aldehyde đi vào. Một acid đi ra, nối với một phosphate. Hai electron rời đi cùng một proton trên NAD⁺. Không có ATP nào tham gia. Enzyme làm tất cả những việc ấy bằng một nguyên tử lưu huỳnh, đầu mút của một cysteine trong túi của nó. Hãy xem lần lượt bốn động tác của @fig:gly-sulfur [@wikipediagapdh2026].

::: figure fig:gly-sulfur {fig=b2-05-sulfur-holds-it width=1}
Bước 6 trong bốn động tác. S là nguyên tử lưu huỳnh của một cysteine của enzyme, B là một base của enzyme, và R thay cho hai nguyên tử carbon kia cùng tay cầm của chúng. *1:* lưu huỳnh tấn công aldehyde. *2:* một hydride đi sang NAD⁺. *3:* một phosphate tự do tấn công. *4:* lưu huỳnh rời đi, và sản phẩm đã xong.
:::

1. *Tấn công.* Cặp electron của lưu huỳnh đi đến carbon của nhóm C=O. Oxygen đón lấy cặp electron của liên kết đôi, rồi nhận một proton. Bây giờ carbon có bốn bạn ghép: R, H, OH và S.
2. *Hydride.* Một base nhận proton của nhóm OH. Oxygen làm lại nhóm C=O của mình và đẩy hydrogen ra *cùng với cặp electron của nó*. Hydride H⁻ này đậu xuống NAD⁺, và một khay được làm đầy. Carbon và lưu huỳnh vẫn ở bên nhau. Đó là một *thioester*, một nhóm C=O có lưu huỳnh bên cạnh.
3. *Lại tấn công.* NADH rời đi, và một NAD⁺ mới vào chỗ của nó. Một phosphate tự do đến. Một nguyên tử oxygen của nó tấn công nhóm C=O, đúng như lưu huỳnh đã làm ở động tác 1.
4. *Lưu huỳnh rời đi.* O⁻ đẩy trở lại, và lần này lưu huỳnh phải đi. Sản phẩm là *1,3-bisphosphoglycerate*. Enzyme lại như cũ.

Vậy là phosphate tự do đã vào, và nó đến từ nước. Đó chính là thứ muối của Harden và Young. Dịch ép nấm men đứng yên khi mọi phosphate tự do đã dùng hết, vì bước 6 không còn bạn ghép.

## Vì sao không có lưu huỳnh thì chẳng được gì {#sec:gly-split-the-fall}

Một aldehyde cũng có thể trao electron cho NAD⁺ rồi nhận nước. Khi đó nó trở thành một acid bình thường. Đường ấy xuống dốc rất xa. Sau đó mà nối một acid với một phosphate thì lại lên dốc rất xa. Ta nói được là bao xa không?

::: example ex:gly-split-the-fall (Một cú rơi, chia làm hai)
Bước 7 toả ra 18,9 kJ/mol, còn ATP + nước → ADP + $\mathrm{P_i}$ toả ra 30,5 kJ/mol (giá trị chuẩn). *Nối 3-phosphoglycerate với một phosphate tự do thì tốn bao nhiêu? Và đường từ aldehyde đến acid bình thường xuống dốc bao xa?*

*Lời giải.* Hãy lấy bước 7 theo chiều ngược, +18,9, rồi cộng ATP + nước, −30,5, cũng theo chiều ngược, +30,5. ATP triệt tiêu. Còn lại là
$$ \text{3-phosphoglycerate} + \mathrm{P_i} \to \text{1,3-bisphosphoglycerate} + \ce{H2O}, \qquad \Delta G'^\circ = \qty{18.9}{} + \qty{30.5}{} = \qty{+49.4}{kJ/mol}. $$
Cả bước 6 có +6,3 kJ/mol. Vậy phần kia, aldehyde với NAD⁺ và nước thành acid bình thường, có
$$ \qty{6.3}{} - \qty{49.4}{} = \qty{-43.1}{kJ/mol}. $$

*Kiểm tra.* Một trang khác cho −50 và +50 cho hai phần [@wikipediagapdh2026]. Độ lớn thì khớp. Chênh lệch 7 kJ/mol cũng cỡ bằng độ nghi ngờ của những bảng như thế, và bạn sẽ còn gặp lại những độ nghi ngờ ấy.
:::

Nếu một enzyme để aldehyde chạy tuột xuống acid bình thường trước, 43 kJ/mol sẽ vào nước dưới dạng nhiệt. Không phân tử nào khác lấy lại được chúng. Lưu huỳnh chặn cú rơi ở nửa đường (@fig:gly-split-fall). Thioester nằm cao hơn acid nhiều. Từ trên ấy, bước sang phosphate chỉ là một bước nhỏ.

::: figure fig:gly-split-fall {fig=b2-05-split-the-fall width=0.97}
Hai lối từ aldehyde đến acid có phosphate (giá trị chuẩn). *Màu xám:* xuống acid bình thường, rồi lên 49 kJ/mol. *Màu xanh lá:* đi qua thioester. Chúng tôi không có độ cao đo được nào cho thioester. Đường nét đứt chỉ nói rằng nó nằm ở giữa.
:::

Đây là mẹo chung của tế bào, và ở Chương 7 bạn sẽ gặp nó thêm hai lần. Electron đi xuống. Carbon đã mất chúng thì không được thả đi, mà *được một nguyên tử lưu huỳnh giữ lại*. Cái gì được giữ như thế thì trao được cho một bạn ghép.

## Cái khay quyết định {#sec:gly-the-tray-decides}

::: example ex:gly-step-six (Khi nào bước 6 chạy?)
Trong hồng cầu có 0,019 mmol/L aldehyde, 1,0 mmol/L phosphate và 0,001 mmol/L sản phẩm. Giá trị chuẩn là +6,30 kJ/mol. *$\Delta G$ là bao nhiêu nếu NADH nhiều bằng NAD⁺? Và là bao nhiêu nếu NAD⁺ nhiều gấp một nghìn lần?*

*Lời giải.* Theo mol/L, phần thứ nhất của thương số là
$$ \frac{\qty{1.0}{} \times 10^{-6}}{(\qty{1.9}{} \times 10^{-5}) \times (\qty{1.0}{} \times 10^{-3})} = \qty{52.6}{}. $$
Khi NADH và NAD⁺ bằng nhau thì chỉ có thế, và
$$ \Delta G = \qty{6.30}{} + \qty{2.579}{} \ln \qty{52.6}{} = \qty{6.30}{} + \qty{10.22}{} = \qty{+16.5}{kJ/mol}. $$
Bước này không chạy. Khi NAD⁺ nhiều gấp 1000 lần, ta cộng thêm $2{,}579 \times \ln(1/1000) = -17{,}8$, và
$$ \Delta G = \qty{16.5}{} - \qty{17.8}{} = \qty{-1.3}{kJ/mol}. $$

*Kiểm tra.* Ở 37 °C, một hệ số mười đáng giá 5,94 kJ/mol, nên một hệ số một nghìn đáng giá 17,8.
:::

Vậy bước 6 chỉ chạy nếu gần như mọi khay đều rỗng. Trang mà từ đó chúng tôi lấy các con số cho tỉ số khoảng 1000 trong phần nước của tế bào [@wikipediaglycolysis2026]. Đó là một đòi hỏi nặng. Mỗi lần chạy, bước này làm đầy một khay, mà khay thì ít. *Phải có ai đó làm rỗng chúng, nếu không đường phân dừng ở bước 6.* Oxygen cuối cùng làm được việc ấy, và một tế bào không có oxygen cũng làm được. Chương sau bắt đầu với câu chuyện này.

::: figure fig:gly-check-six {fig=b2-05-check-step-six width=0.95}
Cho phần tự kiểm tra bên dưới. Dịch ép nấm men với đường: lượng khí đã thoát ra, theo thời gian. Ở chỗ mũi tên, có thứ gì đó được thêm vào. (Các đường do chúng tôi đặt ra, vẽ theo lời kể của bài viết.)
:::

::: check chk:collect-electrons
1. Trong @fig:gly-check-six, khí thoát ra chậm lại rồi lại nhanh lên. Ở mũi tên người ta đã thêm gì, và bước nào nhận nó?
2. Động tác nào của bước 6 thay đổi cuốn sổ electron, và động tác nào thay đổi cuốn sổ phosphate?
3. Vì sao hydrogen của nhóm OH rời đi dưới dạng proton, còn hydrogen của carbon thì dưới dạng hydride?
4. Tỉ số NAD⁺ trên NADH giảm từ 1000 xuống 100. $\Delta G$ của bước 6 thay đổi bao nhiêu? Bước này còn chạy không?
:::
