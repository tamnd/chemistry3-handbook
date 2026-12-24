---
title: Bề rộng đi theo phép tính thế nào
source: content/S15-moles-and-equations/12-honest-numbers/03-how-the-width-travels.md
source_hash: 05ec23d6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Đi thêm một bước.** Bạn có thể bỏ qua mục này mà vẫn đọc được phần còn lại của tập. Mục này hỏi chuyện gì xảy ra với các bề rộng khi bạn đưa chúng vào phép tính. Cuối cùng bạn biết nên bỏ tiền vào đâu khi muốn có một kết quả tốt hơn.

## Trừ thì các bề rộng cộng lại {#sec:sig-difference}

Cái cốc đứng trên một cái cân có độ chia 0,1 g. Trước khi có bọt, cân hiện 118,4 g, và sau đó hiện 115,8 g. Độ hao là 2,6 g. Nó rộng bao nhiêu?

Hãy nghĩ đến trường hợp xấu nhất. Khối lượng thứ nhất có thể là 118,45 g, và khối lượng thứ hai là 115,75 g. Khi đó độ hao là 2,7 g. Hoặc khối lượng thứ nhất là 118,35 g và khối lượng thứ hai là 115,85 g, và độ hao là 2,5 g. Vậy nó là 2,6 g, cộng trừ 0,1 g.

::: figure fig:sig-difference-adds-widths {fig=s15-12-difference-adds-widths width=1}
Hai số đọc với nửa độ chia của chúng, cùng với hiệu dài nhất và hiệu ngắn nhất giữa hai số ấy.
:::

Các con số thì bạn trừ, còn các bề rộng thì bạn cộng. Một bề rộng không bao giờ giúp cho bề rộng khác nhỏ đi.

Điều này dẫn đến một hệ quả đáng gờm. Hai số đọc có khối lượng lớn, còn hiệu của chúng thì nhỏ. Bề rộng không quan tâm đến chuyện ấy. Hãy tưởng tượng có người muốn cân một ông thuyền trưởng theo cách này: cân con tàu có ông ở trên, cân con tàu không có ông, rồi trừ.

::: figure fig:sig-small-difference-of-large {fig=s15-12-small-difference-of-large width=1}
Một con tàu 20 000 tấn và một ông thuyền trưởng 80 kg. Giả sử một cái cân dành cho tàu đúng đến một phần nghìn. Khi đó nửa bề rộng của nó là 20 tấn, và ông thuyền trưởng mất hút trong đó. Các con số là tưởng tượng.
:::

::: example ex:sig-small-difference (Nửa phần trăm của cái gì?)
Một bạn đọc dùng cân nhà bếp có độ chia 1 g. Cái cốc có 118 g trước khi có bọt và 115 g sau đó. Bạn ấy viết: "Cái cân đúng đến 0,5 g trong 118 g. Đó là chưa đến 0,5 phần trăm. Vậy độ hao 3 g của mình cũng đúng đến 0,5 phần trăm." Lỗi nằm ở đâu?

**Bằng lời.** Số phần trăm ấy là của khối lượng nằm trên cân. Độ hao là một con số mới, và nó cần số phần trăm riêng.

**Các bề rộng.** Mỗi số đọc có nửa bề rộng 0,5 g. Độ hao có 0,5 g + 0,5 g = 1 g.

**Tính bằng phần trăm.** 1 g của 3 g là 33 phần trăm, không phải 0,5 phần trăm.

**Kiểm tra bằng ước lượng.** Độ hao nhỏ hơn cái cốc khoảng 40 lần. Vậy số phần trăm của nó phải lớn hơn nhiều so với số phần trăm của cái cốc.
:::

## Chia thì các số phần trăm cộng lại {#sec:sig-percents}

Khi bạn nhân hay chia, gam gặp mililít, và bạn không cộng được 0,05 g với 0,05 mL. Nhưng số phần trăm thì bạn cộng được.

Hãy lấy lại mẩu kim loại ở @ex:sig-density. 24,0 g có nửa bề rộng 0,05 g, và đó là 0,2 phần trăm. 8,9 mL đến từ hai lần đọc ống đong, mỗi lần 0,05 mL. Vậy nó có nửa bề rộng 0,1 mL, và đó là 1,1 phần trăm. Trong trường hợp xấu nhất, khối lượng quá lớn và thể tích quá nhỏ. Khi đó khối lượng riêng quá lớn vì cả hai, tổng cộng 1,3 phần trăm.

::: figure fig:sig-percents-add {fig=s15-12-percents-add width=1}
Hai thanh chỗ chưa chắc của khối lượng và của thể tích, đặt nối đầu nhau. Phần lớn chiều dài là do thể tích.
:::

::: law law:sig-widths (Trường hợp xấu nhất) {lean="none: a rule of thumb for small widths; Volume F3 has the full rule and its reasons"}
1. *Cộng hay trừ:* các nửa bề rộng cộng lại.
2. *Nhân hay chia:* các nửa bề rộng tính bằng phần trăm cộng lại. Điều này đúng khá tốt với những bề rộng vài phần trăm.
3. Con số do đếm có bề rộng bằng 0.

Quy tắc này cho *trường hợp xấu nhất*. Nó coi như mọi bề rộng cùng đẩy về một phía. Điều đó hiếm khi xảy ra, và kết quả thường tốt hơn quy tắc nói.
:::

::: example ex:sig-one-drop (Một giọt, hay một trăm)
Một giọt nước rơi vào cái cốc trên cân bỏ túi có độ chia 0,01 g. Cân hiện 0,05 g. Rồi một trăm giọt rơi xuống, và cân hiện 5,00 g. Bạn biết gì về một giọt?

**Bằng lời.** Cốc rỗng và cốc có nước là hai số đọc, nên nửa bề rộng là 0,01 g, với một giọt cũng như với một trăm giọt. Khi chia cho số giọt, bề rộng cũng được chia đều như khối lượng.

**Một giọt.** 0,05 g ± 0,01 g. Tức là cộng trừ 20 phần trăm.

**Một trăm giọt.** 5,00 g ± 0,01 g. Với một giọt thì đó là 0,0500 g ± 0,0001 g, tức 0,2 phần trăm.

**Kiểm tra bằng ước lượng.** Số một trăm là do đếm và không có bề rộng. Vậy số phần trăm của một giọt bằng số phần trăm của tất cả, và nó nhỏ hơn lúc trước một trăm lần.
:::

Đây lại là mẹo của Chương 1. Ở đó bạn đếm bằng cách cân. Ở đây bạn cân bằng cách đếm. Ở @lab:sig-hundred-drops bạn sẽ tự làm việc này.

::: example ex:sig-burette (Một ống thuỷ tinh có khoá)
Trong phép chuẩn độ của Chương 11, một ống thuỷ tinh có khoá, tức burette, cho chảy ra 20 mL. Các vạch của nó cách nhau 0,1 mL. Thể tích ấy tốt đến đâu?

**Bằng lời.** Bạn đọc ống lúc đầu và lúc cuối. Mỗi số đọc có nửa độ chia, và hai phần ấy cộng lại.

**Bề rộng.** 0,05 mL + 0,05 mL = 0,1 mL. Trong 20 mL thì đó là 0,5 phần trăm.

**Còn với 2 mL?** Bề rộng vẫn là 0,1 mL, và lúc này nó là 5 phần trăm. Vì vậy nhà hoá học lập kế hoạch cho phép chuẩn độ sao cho dùng một phần lớn của ống.
:::

## Bước nào làm hại nhiều nhất? {#sec:sig-which-step-hurts}

Bây giờ hãy trở lại danh sách của bạn với các số từ 1 đến 5. Mỗi thứ trong danh sách đều có một bề rộng. Thanh nào dài nhất?

::: figure fig:sig-which-step-hurts {fig=s15-12-which-step-hurts width=1 interactive=which-step-hurts}
Chỗ chưa chắc của số gam khí mà bạn nói trước. Ở thanh giữa, máy tính có thêm chữ số, còn ở thanh dưới cùng, cái cân có độ chia nhỏ hơn.
:::

- **Cái cân** có 0,05 g trong 5,0 g. Đó là 1 phần trăm, và gần như là cả thanh.
- **Các khối lượng mol** có khoảng 0,01 phần trăm mỗi số. Trong hình bạn khó mà nhìn thấy chúng.
- **Cái cốc đong** không góp gì vào phép tính này. Với 100 mL giấm thì còn dư acid, và với 75 mL cũng vậy. Baking soda là chất hết trước, và chỉ baking soda được tính.
- **Cái đồng hồ** hoàn toàn không có trong phép tính. Nó quan trọng trong bài thực hành, vì khí cần thời gian để thoát ra.
- **Cái máy tính** có bề rộng nhỏ hơn một phần tỉ.

Vậy cái cân nhận số 1. Một cái máy tính tốt hơn không thay đổi gì, còn một cái cân có độ chia 0,01 g làm chỗ chưa chắc nhỏ đi khoảng chín lần. Hãy luôn bắt đầu từ thanh dài nhất.

## Thứ không có trong danh sách {#sec:sig-budget}

Lời dự đoán đúng đến 1 phần trăm. Độ hao trên cân bỏ túi đúng đến 0,4 phần trăm. Vậy mà cái cốc của một người làm cẩn thận vẫn có thể mất đi 2,4 g. Vì sao?

@fig:sig-budget-of-the-milestone gom mọi điều ta biết vào một hình. Chương 6 đã gặp từng thứ một.

::: figure fig:sig-budget-of-the-milestone {fig=s15-12-budget-of-the-milestone width=1}
Những gì có thể làm độ hao của cốc xê dịch, tính bằng gam. Thanh sang trái làm độ hao nhỏ đi, thanh sang phải làm độ hao lớn lên. Hơi nước không có con số ở đây, vì cốc đối chứng đo nó.
:::

- **Hai số đọc:** 0,01 g về mỗi phía.
- **Khí trong chất lỏng:** đến 0,15 g ở lại trong 100 mL, vì nước giữ một phần khí [@ligerbelair2021].
- **Khí trên mặt chất lỏng:** đến 0,24 g, khi có 400 mL khí nằm trong cốc thay chỗ của không khí.
- **Nước bay hơi:** nó làm độ hao lớn lên. Cốc đối chứng cho biết bao nhiêu.

Hai thanh của khí là hai thanh dài nhất, và cùng nhau chúng có thể lấy đi 15 phần trăm. Chúng không nằm trong danh sách năm thứ. Không màn hình nào cho thấy chúng, và không quy tắc nào về chữ số tìm ra chúng. Bạn tìm ra chúng khi nghĩ về cái cốc. Vì thế trang cột mốc yêu cầu một cái cốc thấp và rộng, lắc xoay chậm, và chờ mười phút. Trang ấy không yêu cầu một cái cân đắt tiền hơn.

Hai thứ này không phải là "cộng trừ". Chúng chỉ đẩy về một phía. Một cái cân có độ chia nhỏ hơn không làm chúng nhỏ đi, và làm thêm mười cái cốc nữa cũng không.

## Trường hợp xấu nhất xấu đến đâu? {#sec:sig-worst-case}

Có hai số đọc, mỗi số lệch nhiều nhất 0,005 g. Trường hợp xấu nhất của độ hao là 0,01 g. Nó đến có thường không?

::: figure fig:sig-worst-case-or-likely {fig=s15-12-worst-case-or-likely width=1}
Mười một độ lệch của số đọc thứ nhất và mười một độ lệch của số đọc thứ hai tạo thành 121 cặp. Mỗi cột đếm những cặp cho cùng một kết quả. Trong 121 cặp, có 2 cặp chạm đến mép của trường hợp xấu nhất.
:::

Hãy cắt nửa độ chia thành từng phần nghìn gam: −5, −4 và cứ thế đến +5. Mỗi số đọc có 11 độ lệch, và tất cả là 121 cặp. Chỉ một cặp cho +10, và một cặp cho −10. Nhưng 91 trong 121 cặp nằm giữa −5 và +5. Vậy trong bốn lần thì ba lần độ hao lệch không quá một nửa của trường hợp xấu nhất.

Vì thế nhà hoá học dùng một quy tắc tinh hơn khi có nhiều điều phụ thuộc vào con số. Tập F3 có quy tắc ấy ở Chương 6. Quy tắc của chương này hứa quá ít, và không bao giờ hứa quá nhiều, miễn là bạn đã tìm ra mọi thanh.

::: check chk:how-the-width-travels
1. @fig:sig-check-travel có ba phép tính với nửa bề rộng. Nửa bề rộng của mỗi kết quả là bao nhiêu?
2. Có người có 200 cái đinh vít giống nhau và một cái cân nhà bếp có độ chia 1 g. Làm thế nào để tìm khối lượng của một cái đinh vít đến khoảng 0,01 g?
3. Để có nồng độ, bạn chia số mol cho số lít. Số mol đúng đến 0,5 phần trăm, và thể tích đúng đến 4 phần trăm. Nên thay dụng cụ nào tốt hơn trước?
:::

::: figure fig:sig-check-travel {fig=s15-12-check-travel width=0.95}
Ba phép tính cho câu hỏi thứ nhất.
:::
