---
title: Những năm yên tĩnh trong một danh sách
source: content/T4-industrial-chemistry/14-living-beside-a-plant/07-quiet-years.md
source_hash: ec209b5d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số dưới đây do một chương trình đếm. Chưa ai làm bài thực hành này với bút chì và đồng hồ.

Câu hỏi dự đoán hỏi xem mười năm yên tĩnh có nói lên điều gì không. Câu trả lời là một công thức (@sec:rtk-ten-quiet). Ở đây bạn nhìn vào một danh sách thật, đếm, và xem công thức có liên quan gì đến nó không.

::: lab lab:rtk-quiet-years (Những năm yên tĩnh trong một danh sách) {kind=data data=T4/accidents-by-year materials=none}

Danh sách có 23 tai nạn với ammonium nitrate, một loại phân bón, từ năm 1916 đến năm 2020 [@wikipediaammoniumnitratelist2026]. Vụ nào cũng có người chết. Những vụ tấn công, và những đám cháy do có người cố ý đốt, đã được bỏ ra. Với một vụ, West năm 2013, nguyên nhân còn tranh cãi. Quy tắc khác sẽ cho số đếm khác. Bảng chỉ ghi các năm.

| Các năm | Tai nạn vào năm |
| :--- | :--- |
| 1916 đến 1920 | 1916, 1916, 1916 |
| 1921 đến 1970 | 1921, 1921, 1924, 1942, 1947, 1947, 1959, 1963 |
| 1971 đến 2020 | 1972, 1994, 1994, 1998, 2001, 2004, 2004, 2004, 2007, 2013, 2015, 2020 |

1. *Hãy đoán trước.* Hãy cắt một trăm năm từ 1921 đến 2020 thành mười thập kỉ. Trong mười thập kỉ ấy có bao nhiêu thập kỉ không có tai nạn nào? Tôi đoán: ______
2. Hãy đếm số tai nạn trong từng thập kỉ: 1921 đến 1930, 1931 đến 1940, và cứ thế. Hãy vẽ mười cột.
3. Hãy tính trung bình cho một thập kỉ.
4. Bây giờ hãy đếm các thập kỉ. Có bao nhiêu thập kỉ có 0 tai nạn, bao nhiêu có 1, 2, 3, 4 và 5?
5. Hãy tính xem sự ngẫu nhiên sẽ cho gì. Cột đầu tiên là $10\,\mathrm{e}^{-2} = 1{,}35$ thập kỉ không có vụ nào. Mỗi cột sau bằng cột trước nhân với $2/k$. Hãy tính tiếp đến $k = 5$.
6. Hãy vẽ hai dãy cạnh nhau: số bạn đếm và số theo quy tắc.
7. Năm mươi năm đầu có 8 tai nạn, năm mươi năm sau có 12. Mối nguy có tăng lên không? Hãy dùng căn bậc hai của số đếm (@eq:cha-root) trước khi trả lời.
8. Hãy viết một câu về những năm từ 1973 đến 1993. Câu ấy không được có chữ "an toàn".
:::

## Bạn nên tìm thấy gì {#sec:rtk-quiet-found}

Hãy che phần này lại cho đến khi bạn vẽ xong các cột.

::: figure fig:rtk-lab-count-by-decade {fig=t4-14-lab-count-by-decade width=1}
Bên trái là số tai nạn trong mỗi thập kỉ. Bên phải là số thập kỉ có 0, 1, 2, 3, 4 hay 5 tai nạn, cùng với quy tắc cho các sự kiện hiếm vẽ bằng vòng tròn.
:::

*Các thập kỉ.* Chúng có 3; 0; 3; 1; 1; 1; 0; 3; 5 và 3 tai nạn, tất cả là 20 (@fig:rtk-lab-count-by-decade). Vậy trung bình là 2.

*Số đếm và quy tắc.* Có hai thập kỉ không có vụ nào.

| Số tai nạn trong một thập kỉ | 0 | 1 | 2 | 3 | 4 | 5 |
| :------------------ | --: | --: | --: | --: | --: | --: |
| đếm được | 2 | 3 | 0 | 4 | 0 | 1 |
| theo quy tắc | 1,4 | 2,7 | 2,7 | 1,8 | 0,9 | 0,4 |

Hai dãy không khớp nhau lắm. Không thập kỉ nào có hai tai nạn, dù theo quy tắc thì hai vụ là một trong những trường hợp hay gặp nhất. Nhưng mười thập kỉ là ít. Đếm được 0 ở chỗ chờ đợi 2,7 thì cứ một trăm lần có khoảng bốn lần xảy ra do may rủi. Quy tắc cho đúng *kiểu* bức tranh: vài thập kỉ trống, nhiều thập kỉ có vài vụ, thỉnh thoảng một thập kỉ đầy.

*Hai nửa.* Hiệu của chúng là 4. Số đếm thứ nhất lệch khoảng 3, số đếm thứ hai lệch khoảng 3,5. Hiệu của hai số đếm lệch nhiều hơn từng số, ở đây là $\sqrt{8+12} = 4{,}5$. Vậy con số 4 không phải là dấu hiệu của một thay đổi. Nghiên cứu với danh sách dài hơn cũng đi đến câu trả lời ấy [@sin2026].

*Những năm yên tĩnh.* Một câu có thể viết là: "Từ năm 1973 đến năm 1993, trong danh sách này không có tai nạn nào như thế, và với trung bình 2 vụ một thập kỉ thì cứ một trăm lần thử có khoảng một hai lần như vậy do may." Thế là hiếm. Nhưng chúng ta đã *chọn ra* khoảng trống dài nhất của một thế kỉ, sau khi đã nhìn thấy nó. Trong một trăm năm có nhiều chỗ mà một khoảng trống như thế có thể bắt đầu. Đây lại là tấm bia vẽ sau (@sec:rtk-hundred-towns).

## Không thành công? {#sec:rtk-quiet-not}

*Các thập kỉ của bạn có những con số khác.* Hãy xem lại các ranh giới. Năm 1970 thuộc về 1961 đến 1970, còn năm 2020 thuộc về thập kỉ cuối. Ba tai nạn năm 1916 nằm trước thập kỉ đầu tiên, nên ở đây không tính.

*Tổng của bạn không phải là 20.* Hai tai nạn trong một năm là hai vụ. Năm 2004 có ba.

*Các cột theo quy tắc của bạn cộng lại chưa đến 10.* Đúng là phải như thế. Một vài phần trăm số thập kỉ thuộc về trường hợp có từ sáu tai nạn trở lên.

## Thay đổi một điều {#sec:rtk-quiet-change}

Hãy bắt đầu từ năm 1916 thay vì 1921: 1916 đến 1925, 1926 đến 1935, cho đến 2006 đến 2015. Khi đó các thập kỉ có 6; 0; 1; 2; 2; 1; 0; 2; 5 và 3 tai nạn. Số thập kỉ trống vẫn là hai, nhưng "thập kỉ tệ nhất của thế kỉ" bây giờ là thập kỉ đầu tiên. Chẳng có gì xảy ra ngoài một ranh giới mới. Hãy cẩn thận với mọi câu bắt đầu bằng "thập kỉ tệ nhất".

*Danh sách bỏ sót điều gì.* Nó chỉ có những tai nạn mà ai đó đã viết lại, và trong danh sách này chỉ có những vụ có người chết. Một tai nạn xưa ở nơi không có báo chí thì dễ bị thiếu. Vậy "nhiều hơn từ năm 1990" cũng có thể nghĩa là "được ghi lại nhiều hơn". Danh sách cũng không nói mỗi năm người ta làm ra và chở đi bao nhiêu tấn, mà trong thế kỉ ấy lượng này đã tăng. Tính số vụ cho mỗi triệu tấn thì sẽ là câu hỏi hay hơn. Chúng tôi không tìm thấy bảng mở nào về điều đó.
