---
title: Hình ảnh này dừng ở đâu
source: content/P4-chemical-kinetics/07-counting-collisions/05-where-the-picture-stops.md
source_hash: 7a0923f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cách tốt để hiểu một mô hình là đẩy nó đến khi nó vỡ. Mô hình của chương này có các quả cầu cứng, một cuộc gặp của hai hạt, và một ngưỡng. Mỗi thứ trong đó đều có thể sai, và với mỗi trường hợp đều có một phản ứng khí.

## Bị bắt từ xa {#sec:hit-pull}

Các phòng thí nghiệm đo vết dung môi trong không khí của các căn phòng bằng một thiết bị dùng ion. Một phân tử nước có thêm một proton, $\ce{H3O+}$, gặp một phân tử acetone và trao cho nó một proton. Thiết bị cần hằng số tốc độ, và Tunga Salthammer cùng nhóm của ông đã tính nó cho nhiều chất [@salthammer2023]. Với acetone, họ có $3{,}2$ đến $3{,}6 \times 10^{-9}\ \mathrm{cm^3}$ trên phân tử và giây, ở 80 °C của thiết bị. Lí thuyết đứng sau những con số này đúng đến 10 đến 25 phần trăm.

Bây giờ hãy tính với các quả cầu. Hai phân tử nặng hơn nitơ và lớn hơn một chút, vậy hãy lấy 0,60 nm². Ở 353 K, tốc độ tương đối là 722 m/s. Mọi cuộc gặp cộng lại cho $4{,}3 \times 10^{-10}$. Đó là khi không có ngưỡng và không có thừa số không gian, mà nó vẫn *chậm quá tám lần*. Giới hạn tốc độ của @sec:hit-constant đã bị phá.

::: figure fig:hit-above-one {fig=p4-07-factor-above-one width=1}
Một quả cầu thì phải bị đụng vào. Một ion thì kéo. Phân tử acetone có một phía âm và một phía dương. Nó quay về phía điện tích, và đường đi của nó cong lại. Cái đĩa mà từ đó nó bị bắt có diện tích gấp tám lần diện tích của hai vật.
:::

Sai ở đâu? Các quả cầu không làm gì cho đến khi chúng chạm nhau. Nhưng một điện tích kéo một phân tử phân cực từ xa. Phân tử đáng lẽ bay trượt thì bị bắt lại, và tấm bia lớn hơn hai vật rất nhiều: 4,8 nm² thay vì 0,60. Vậy $P = 8$, và đây không phải là một phần của cái gì cả. Nó nói với bạn rằng $\sigma$ là diện tích sai.

## Những cặp ở lại, và ba phân tử gặp nhau {#sec:hit-stay}

Hai quả cầu chạm nhau rồi rời nhau. Việc ấy mất bao lâu? Thời gian để đi hết một đường kính là $0{,}37\ \mathrm{nm}/671\ \mathrm{m/s}$, khoảng 0,55 picôgiây. Trong một căn phòng, mỗi phân tử chỉ dành 0,4 phần trăm thời gian của mình để chạm vào phân tử khác. Phần còn lại là bay.

Hai phân tử thật có thể ở lại lâu hơn. Nếu hút nhau, chúng có thể quay quanh nhau nhiều vòng, như hai người khiêu vũ nắm tay nhau, cho đến khi tình cờ có đủ năng lượng nằm đúng chỗ. Trong thời gian ấy, năng lượng của cuộc gặp trải ra trên mọi lò xo của cặp. Với một cặp như thế, đường nối hai tâm lúc chạm nhau lần đầu không quyết định điều gì.

::: figure fig:hit-stay {fig=p4-07-partners-that-stay width=1}
Hai kiểu gặp nhau, vẽ bằng khoảng cách theo thời gian. Các quả cầu cứng đến rồi đi trong nửa picôgiây. Hai phân tử hút nhau có thể ở lại nhiều vòng, rồi chúng rời nhau, theo chiều thuận hoặc chiều nghịch.
:::

Còn ba phân tử thì sao? Trong không khí, phản ứng $\ce{2NO + O2 -> 2NO2}$ có tốc độ $k[\ce{NO}]^2[\ce{O2}]$, và "ba phân tử gặp nhau" là một hình ảnh hấp dẫn (P2, Chương 6). Hãy đếm. Trong lúc hai quả cầu chạm nhau, tức 0,55 ps, một quả thứ ba có thể đến. Điều này cho nhiều nhất $4{,}6 \times 10^{-32}\ \mathrm{cm^6}$ trên giây cho một hằng số bậc ba. Đo được là $2{,}0 \times 10^{-38}$ [@atkinson2004, trang 1573], nhỏ hơn hai triệu lần. Vậy các cuộc gặp của ba phân tử không hề quá hiếm đối với phản ứng này. Chúng nhiều hơn mức cần rất xa. Phép đếm không loại được hình ảnh ấy. Đồ thị tiếp theo thì loại được.

## Càng ấm càng chậm {#sec:hit-slower}

::: figure fig:hit-slower {fig=p4-07-slower-when-warmer width=0.85}
Hằng số của $\ce{2NO + O2}$ từ 270 đến 600 K, đặt cạnh mô hình với ngưỡng thấp nhất có thể có, là 0. Mô hình chỉ có thể đi lên. Hằng số đo được tụt xuống còn một phần ba.
:::

Trong mô hình này, hằng số tăng theo nhiệt độ, luôn luôn. Ngay cả khi không có ngưỡng thì vẫn còn $\sqrt T$ của tốc độ. Nhưng $\ce{2NO + O2}$ *chậm* lại khi bạn làm ấm nó, ba lần từ 270 đến 600 K. Không cách chọn $\sigma$, $E_0$ và $P$ nào bắt được một quả cầu làm thế.

Lối thoát là một cặp. Nếu hai phân tử giữ nhau được một lúc và phân tử thứ ba đến với *cặp* ấy, thì điều quyết định là có bao nhiêu cặp. Khí ấm có ít cặp hơn, vì các cặp rã ra. Chương 6 có cân bằng mà bạn cần cho việc này, và Chương 5 cho thấy một độ dốc nhỏ hơn 0 như thế.

## Điều các quả cầu không biết {#sec:hit-limits}

::: figure fig:hit-balls {fig=p4-07-what-balls-do-not-know width=1}
Những gì một quả cầu cứng bỏ qua: một hình dạng, các lò xo bên trong, một lực kéo từ xa, và đường quay về.
:::

Hãy gom danh sách lại, và đặt bên cạnh mỗi điểm thứ sửa được nó.

| Mô hình nói | Sự thật | Ai sửa |
| --- | --- | --- |
| Phân tử là một quả cầu | Nó có các phía, và nó phải xoay | Chương 8 đếm các cách đứng trên đèo |
| Bên trong không có gì chuyển động được | Các lò xo nhận năng lượng rồi trả lại | Chương 9 lắc một phân tử đến khi nó vỡ |
| Trước khi chạm thì chẳng có gì xảy ra | Điện tích và các cực kéo nhau | P14 theo từng cuộc gặp một |
| $P$ và $\sigma$ được chọn sau khi đã biết kết quả | Một lí thuyết phải đoán trước được chúng | Chương 8, với một entropy |
| Nó nói về một chiều | Hằng số của hai chiều bị cân bằng buộc vào nhau | Chương 8 |

Dòng cuối là dòng nghiêm trọng nhất. Ở P2, bạn đã thấy rằng $k_\text{forward}/k_\text{back}$ là hằng số cân bằng, và P3 nối nó với năng lượng *và* entropy. Các quả cầu không có entropy nào để đưa ra. Nếu bạn chọn một $P$ cho chiều đi và một $P$ cho chiều về, không có gì trong mô hình nói với bạn rằng hai số ấy thuộc về nhau.

Vậy mô hình này có tệ không? Hãy hỏi xem bạn muốn gì ở nó. Nó cho bạn giới hạn tốc độ từ một kích thước và một khối lượng, và giới hạn này đúng đến một thừa số hai. Nó cho hàm mũ, có kèm lí do. Và nó cho $P$, một dấu hiệu đo được, nói xem một phân tử không giống quả cầu đến mức nào. Với ba dòng đại số thì đó là một vụ mùa bội thu.

::: check chk:where-the-picture-stops
1. Một cặp khí trung hoà có $P = 0{,}01$, và một ion với một phân tử phân cực có $P = 8$. Bạn có thể đọc số nào trong hai số như một phần của các cuộc gặp, và vì sao số kia thì không?
2. Một phản ứng của hai khí chậm lại khi được làm ấm. Câu nào nói ra thì an toàn: "ngưỡng nhỏ hơn 0", hay "đó không phải là một cuộc gặp đơn giản"?
3. Một cặp phải ở lại với nhau lâu gấp bao nhiêu lần 0,55 ps, để ở $\const[4]{p_std}$ trong đa số trường hợp nó gặp được một phân tử thứ ba trong thời gian ấy?
4. Trong @fig:hit-check-stops, mỗi trường hợp phá một giả thiết của mô hình. Hãy ghép chúng lại.
:::

::: figure fig:hit-check-stops {fig=p4-07-check-picture-stops width=1}
Cho câu 4 của phần tự kiểm tra. Bốn trường hợp ở bên trái, và bốn giả thiết ở bên phải.
:::
