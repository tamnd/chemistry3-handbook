---
title: Chiếc ống trong đất
source: content/P7-electrochemistry/12-rust-and-its-map/08-a-pipe-in-the-soil.md
source_hash: 60d5d5e6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một bảng tính, hoặc một máy tính bỏ túi và một giờ. Một chương trình đã gõ các số đọc từ ảnh chụp những trang in và thử chúng với các tổng mà bản báo cáo in ra. Chưa có người nào so chúng với bản giấy.

## Câu hỏi {#sec:pou-lab-question}

Một chiếc ống mất bao nhiêu gam sắt trong bảy năm, nếu bạn chỉ có một dòng điện mà cứ vài tháng lại có người đọc? Và ống nào ngồi ở vùng nào của bản đồ?

Các ống là những ống ở đầu chương. Mỗi ống dài 35,5 cm, bằng loại ống sắt đen có đường kính trong 3,8 cm, hai đầu bịt nắp cao su. Bên ngoài, mỗi ống có 464,5 cm² sắt nằm trong đất, ở độ sâu 0,92 m. Mỗi nơi trong bốn nơi có mười sáu ống, và sau 1, 2, 4 và 7 năm có vài ống được lấy lên [@schwerdtfeger1971].

::: lab lab:pou-pipe-in-the-soil (Số gam từ một dòng điện) {kind=data data=P7/soil-1971 materials=none}

Đây là các số đọc của hai ống. F8 nằm ở Berwick Lock, C8 ở Sardis Dam. $E$ so với nửa pin đồng và đồng sulfat, còn $I_0$ là dòng điện của gỉ cho cả ống, do tác giả tính từ hai chỗ gãy của mỗi đường cong. Một số ngày đã được sửa: bản báo cáo in 2180 cho F8, còn ngày tháng của nó cho 2107.

| F8, ngày | $E$, V | $I_0$, mA | C8, ngày | $E$, V | $I_0$, mA |
| --- | --- | --- | --- | --- | --- |
| 140 | −0,628 | 4,9 | 133 | −0,828 | 0,68 |
| 225 | −0,638 | 1,7 | 216 | −0,810 | 0,24 |
| 308 | −0,635 | 2,3 | 322 | −0,810 | 0,13 |
| 400 | −0,635 | 5,3 | 397 | −0,802 | 0,13 |
| 532 | −0,660 | 3,5 | 525 | −0,805 | 0,10 |
| 652 | −0,553 | 5,0 | 666 | −0,808 | 0,11 |
| 751 | −0,578 | 3,3 | 749 | −0,808 | 0,10 |
| 877 | −0,587 | 6,5 | 889 | −0,799 | 0,09 |
| 1017 | −0,613 | 6,2 | 986 | −0,782 | 0,07 |
| 1136 | −0,417 | 2,1 | 1099 | −0,790 | 0,04 |
| 1262 | −0,560 | 2,4 | 1246 | −0,830 | 0,04 |
| 1380 | −0,553 | 2,1 | 1336 | −0,792 | 0,03 |
| 1484 | −0,500 | 2,2 | 1481 | −0,790 | 0,02 |
| 1618 | −0,337 | 1,7 | 1607 | −0,799 | 0,02 |
| 1717 | −0,556 | 1,0 | 1747 | −0,790 | 0,02 |
| 1856 | −0,450 | 0,8 | 1854 | −0,800 | 0,02 |
| 2107 | −0,531 | 0,6 | 2078 | −0,787 | 0,01 |
| 2235 | −0,530 | 0,4 | 2232 | −0,790 | 0,01 |
| 2396 | −0,545 | 0,5 | 2417 | −0,790 | 0,01 |
| 2669 | −0,328 | 0,4 | 2660 | −0,797 | 0,02 |

**Việc của bạn.** Tính tay một ống, hoặc tính cả hai bằng bảng tính.

1. Hãy chỉ ra rằng 1 mA trong một ngày lấy đi 25,0 mg sắt, nếu mỗi nguyên tử nhường hai electron.
2. Lấy dòng điện thứ nhất làm dòng điện của mọi ngày trước lần đọc đầu tiên. Rồi cộng các dải: trung bình của hai dòng điện cạnh nhau, nhân với số ngày giữa chúng. Tổng có đơn vị mA nhân ngày.
3. Đổi tổng ấy ra gam. Đó là khối lượng bạn dự đoán.
4. Chia khối lượng cho diện tích và cho 7,87 g/cm³. Cả thảy là bao nhiêu micrômét, và trong một năm là bao nhiêu?
5. Hãy nhìn các dòng điện của F8 từ năm đầu đến năm cuối. Phần nào của số sắt đã mất rơi vào ba năm đầu?
6. Cộng 0,31 V vào mỗi $E$, bạn có nó so với SHE. Tìm điện thế thấp nhất và cao nhất của mỗi ống. Đất ở Berwick có pH từ 7,9 đến 8,5, còn ở Sardis từ 5,4 đến 6,0. Vẽ hai ống thành hai cái hộp trên một bản chép của @fig:pou-map-of-iron.
7. Trước khi lật trang, hãy viết ra: bản đồ gọi ống nào là ống an toàn hơn?
:::

Một con số để thử bảng tính của bạn: đến ngày 400, ống F8 phải có 1482 mA nhân ngày.

::: example ex:pou-pipe (Một dòng của bản báo cáo)
Một chiếc ống có dòng điện 2,8 mA trong 140 ngày. Như thế là bao nhiêu sắt?

*Điện tích.* $2{,}8\times10^{-3} \times 140 \times 86{\,}400 = \qty{3.39e4}{C}$.

*Sắt.* $\qty{3.39e4}{C} \times 55{,}85/(2 \times 96{\,}485) = 9{,}8$ g.

*Cách ngắn.* $2{,}8 \times 140 \times 25{,}0 = 9800$ mg.
:::

Hãy tự làm phần của mình trước. Phần còn lại của trang có các khối lượng đã cân và kết quả của chúng tôi.

## So sánh {#sec:pou-lab-compare}

Bốn ống nằm đủ bảy năm, với tổng của chúng tôi và với cái cân:

| Ống | Nơi chôn | Tổng của chúng tôi, mA nhân ngày | Tính ra, g | Cân được, g |
| --- | --- | --- | --- | --- |
| F8 | Berwick Lock | 6710 | 168 | 125 |
| E8 | Bonnet Carre | 4140 | 104 | 71 |
| D8 | Grenada Dam | 2580 | 65 | 55 |
| C8 | Sardis Dam | 254 | 6,4 | 4,8 |

::: figure fig:pou-soils-of-the-report {fig=p7-12-soils-of-the-report width=1}
Khối lượng tính ra so với khối lượng cân được cho mười sáu ống, trên hai thang mà mỗi bậc là một lần nhân mười. Nằm trên đường chéo thì hai số bằng nhau. Dải tô rộng 1,5 lần về mỗi phía. Số liệu từ [@schwerdtfeger1971].
:::

**Thứ tự thì đúng.** Dòng điện xếp bốn loại đất theo đúng thứ tự của cái cân, trên một khoảng rộng 26 lần. Không ai phải đào mới biết Sardis là chỗ yên tĩnh.

**Độ lớn hơi cao.** Với mỗi ống trong mười sáu ống, hãy chia khối lượng tính ra cho khối lượng cân được. Trung bình là 1,3. Ở Berwick là 1,4, ở Bonnet Carre 1,7, và ở hai nơi kia 1,1. Một lí do có thể nằm ở số 2 của chúng ta. Nếu mỗi nguyên tử sắt nhường ba electron, mọi khối lượng tính ra sẽ giảm một phần ba. Một lí do khác nằm ở quãng thời gian giữa hai lần đọc. Bạn đã kẻ một đường thẳng qua ba tháng, mà không ai nhìn thấy ba tháng ấy.

**Tốc độ giảm dần.** Ở F8 dòng điện đi từ 4,9 mA xuống 0,4 mA. Đến ngày 1017, hai phần ba số sắt đã đi rồi. Vậy đừng bao giờ lấy phần mất của năm đầu nhân năm mươi làm phần mất của năm mươi năm. Con số ấy sẽ lớn quá xa.

## Bây giờ đến bản đồ {#sec:pou-lab-map}

::: figure fig:pou-pipes-on-the-map {fig=p7-12-pipes-on-the-map width=1}
Bốn ống trên bản đồ của sắt. Mỗi hộp có khoảng điện thế của ống trong bảy năm và khoảng pH của đất nơi ấy. Con số là phần mất đã cân. Số liệu từ [@schwerdtfeger1971], các đường biên như trong @fig:pou-map-of-iron.
:::

C8 nằm trọn trong vùng "tan". F8 nằm trọn trong các vùng của chất rắn. Vậy theo bản đồ, F8 có chỗ tốt hơn. Cái cân nói ngược lại, 125 g so với 4,8 g.

Bản đồ sai chăng? Không. C8 có thể tan, và nó tan thật. Nhưng đất ở Sardis ướt đến tận mặt, và tác giả đọc điện thế thấp ấy, chừng −0,8 V trên thang của bản báo cáo, như dấu hiệu rằng có ít oxygen tới. Không có bên nhận thì không gì đi nhanh được. F8 có oxygen. Chất rắn của nó bền, nhưng không đóng được cửa.

Vậy hãy nhớ cặp ống này khi có người chỉ vào bản đồ và nói "an toàn" hay "xấu". Hộp của C8 ở trong vùng xấu mà hầu như chẳng mất gì. Hộp của F8 ở trong vùng tốt mà đã mất một phần ba milimét quanh cả ống.

Tấm bản đồ chỉ có sắt và nước cũng bỏ sót nhiều thứ. Trong đất có carbon dioxide, lưu huỳnh và các sinh vật. Đọc bản báo cáo, ta không biết những chất rắn nào nằm trên các ống ấy.

## Thay đổi một điều {#sec:pou-lab-change}

- Bỏ đi cứ hai số đọc của F8 một số, và tính lại khối lượng. Nó đổi bao nhiêu? Điều ấy nói gì về những tháng giữa hai lần đến?
- Thư mục số liệu cũng có số đọc của E8 và D8. Ở D8, có những tháng điện thế nhảy 0,25 V. Dòng điện có nhảy theo không?
- Tính phần mất của F8 với ba electron cho mỗi nguyên tử. Nó có gần cái cân hơn không? Hãy làm như vậy cho cả bốn ống. Một quy tắc có dùng được cho cả bốn không?
