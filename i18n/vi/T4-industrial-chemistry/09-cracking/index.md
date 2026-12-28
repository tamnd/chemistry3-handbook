---
title: Cracking
source: content/T4-industrial-chemistry/09-cracking/index.md
source_hash: 1c2af90e
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:crk-opening-from-the-air {fig=t4-09-opening-from-the-air width=1}
Một nhà máy cracking hơi nước bên một con sông, nhìn từ trên không vào một ngày tháng 9 năm 2020. Trang có tấm ảnh nói rằng hôm ấy có thứ gì đó hỏng, và khí được đốt ở đỉnh ngọn đuốc cao cho an toàn. Dải hình ở dưới cho thấy điều xảy ra bên trong các lò, với nhiệt độ lấy từ một mô hình đã công bố.
:::

Một ống thép treo trong lửa. Nó dài khoảng 20 m, bằng hai chiếc xe buýt, và thành ống rực sáng. Khí chạy qua ống, và bạn chưa kịp đếm "một" thì khí đã ra khỏi đó.

Trong khoảng thời gian ấy khí nóng thêm gần 250 độ, và phần lớn phân tử của nó đã vỡ. Ở cuối ống có một thiết bị làm mát chờ sẵn, và nó lập tức lấy đi hàng trăm độ (@fig:crk-opening-from-the-air). Nếu thiết bị ấy đến chậm vài giây thì nhiều phần của món tốt đã lên đường thành muội.

Món tốt ấy là ethene (etilen). Mỗi năm thế giới làm ra khoảng 234 triệu tấn [@wikipediaethylene2026], nhiều hơn bất cứ hợp chất hữu cơ nào khác. Cái túi trong bếp nhà bạn đã khởi đầu là chất khí này, và cái chai, đường ống dưới con phố, chất chống đông trong xe hơi cũng thế [@doeethylene2000].

Vậy làm sao để bẻ vỡ một phân tử trong một phần tư giây, và dừng lại đúng lúc?

::: figure fig:crk-three-views-cracking {fig=t4-09-three-views-cracking width=1}
Cracking trong ba cách nhìn: một cái ống trong lửa, một phân tử bị vỡ, và một dòng kí hiệu.
:::

Dòng kí hiệu trong @fig:crk-three-views-cracking trông thật hiền lành:

$$\ce{C2H6(g) <=> C2H4(g) + H2(g)}.$$

Nó giấu hai điều. Phân tử không vỡ như dòng ấy nói, liền một mạch và trong một bước. Và dòng ấy không dừng ở chỗ chúng ta muốn nó dừng.

::: figure fig:crk-look-here-first {fig=t4-09-look-here-first width=1}
Hãy nhìn vào đây trước. Ethene là một ga dọc đường, không phải ga cuối. Ở 850 °C, ga cuối là muội và hydrogen.
:::

@fig:crk-look-here-first là hình nên nhớ. Nhà máy cracking không làm ra thứ bền nhất. Nó làm ra một thứ nằm trên đường đi, rồi nhảy xuống.

> **Một trang để đọc, không phải để làm thử.** Không có gì trong chương này là việc để làm ở nhà. Không ai đun chất dẻo, sáp hay dầu để xem chúng bị cracking, dù chỉ một ít. Dầu nóng và sáp nóng làm người ta bỏng và làm nhà cháy. Tập F2 cho thấy một giọt nước làm gì trong một cái chảo nóng (@sec:rsk-drop-under-the-oil). Các bài thực hành ở đây làm bằng giấy.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói từ nhiệt độ nào thì ethane (etan) có thể thành ethene, và hơi nước làm gì ở đó;
- vẽ dây chuyền các gốc tự do, và đếm xem một vòng của nó dùng gì và tạo ra gì;
- tính phản ứng đi được bao xa trong một thời gian cho trước;
- đọc một bảng hiệu suất theo khối lượng, và nói nguyên liệu nào cho ra gì;
- xếp đúng thứ tự các tháp của phần lạnh, và nói vì sao phần ấy đòi nhiều công suy nghĩ chẳng kém cái lò;
- điền bảng tính sổ của một tấn ethene.

## Bạn đã sẵn sàng chưa?

1. Một gốc tự do có một electron độc thân. Nó gặp một phân tử mà mọi electron đều đã thành cặp. Sau khi chúng phản ứng, có bao nhiêu electron độc thân?
2. Sau 3 s thì một nửa của một chất đã mất, và phản ứng có bậc một. Sau 9 s còn lại bao nhiêu?
3. Một nhà máy biến đổi được 60 phần trăm nguyên liệu trong một lượt và đưa phần còn lại về chỗ bắt đầu. Cuối cùng bao nhiêu nguyên liệu được biến đổi, nếu không có gì rò rỉ?

Đây là các câu trả lời. Ở câu 1 lại là một, vì số lẻ thì vẫn lẻ (@sec:rad-wheel). Ở câu 2 là một phần tám, sau ba chu kì bán huỷ. Ở câu 3 là toàn bộ. Nếu hai trong ba câu đến ngay với bạn thì hãy đi tiếp. Nếu không, hãy đọc các khung.

> **Một vào, một ra.** Khi một gốc tự do phản ứng với một phân tử thường, trong các sản phẩm lại có một gốc tự do. Vì thế việc này có thể nối tiếp mãi trong một *phản ứng dây chuyền* (@def:rad-chain-reaction). Chỉ khi hai gốc tự do gặp nhau thì cả hai mới biến mất.

> **Đồng hồ của phản ứng bậc một.** Cứ mỗi *chu kì bán huỷ* thì một nửa của phần đang có mất đi, dù phần ấy nhiều hay ít (@def:fas-half-life). Khi nóng hơn thì chu kì bán huỷ ngắn lại, và phương trình Arrhenius cho biết ngắn đi bao nhiêu (@law:fas-arrhenius).

> **Đi thêm một vòng.** Phần chưa phản ứng trở về chỗ bắt đầu: đó là *dòng tuần hoàn* (@def:rec-recycle). Vì thế một nhà máy sống được với một phản ứng chỉ đi được nửa đường trong một lượt (@def:rec-single-pass-conversion).

## Dự đoán

Một lò cracking giữ khí ở 850 °C trong một phần tư giây, và làm ra một lượng ethene khá tốt. Bây giờ khí chảy chậm đi một nửa, nên ở trong ống lâu gấp đôi. Từ mỗi tấn ethane, lượng ethene ra khỏi ống sẽ thế nào?

- gấp đôi
- nhiều hơn một chút
- ít hơn

Hãy viết ra một câu trả lời và một lí do. @sec:crk-station sẽ trở lại với nó.
