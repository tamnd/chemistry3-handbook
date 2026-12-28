---
title: Con số nào quan trọng?
source: content/T3-green-chemistry/10-life-cycle-assessment/05-which-number-matters.md
source_hash: 9a2037f3
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một kết quả, 4,26 kg. Bây giờ đến phần hay nhất, và nhiều bản báo cáo bỏ nó đi. Nếu bạn đã làm sai ở đâu đó, con số này sẽ đổi bao nhiêu? Và sai ở chỗ nào thì đau?

## Mỗi lần một thay đổi {#sec:lca-one-at-a-time}

Hãy lấy bảng cân đối của chiếc áo. Làm cho một con số đầu vào nhỏ đi 25 phần trăm, rồi lớn lên 25 phần trăm, và mỗi lần lại tính tổng. Mọi con số đầu vào khác đứng yên. Rồi trả con số ấy về chỗ cũ và lấy con số tiếp theo.

::: figure fig:lca-tornado {fig=t3-10-lca-tornado width=1 interactive=lca-tornado}
Sáu con số đầu vào của chiếc áo, mỗi lần một con số, xuống và lên 25 phần trăm. Thanh dài nhất nằm trên cùng. Trên màn hình, bạn chọn độ lớn của thay đổi.
:::

::: definition def:lca-sensitivity (Phân tích độ nhạy) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **phân tích độ nhạy** hỏi rằng kết quả của một bảng cân đối dịch đi bao nhiêu khi một con số đầu vào dịch đi. Ở dạng đơn giản nhất, người ta đổi một con số đầu vào duy nhất và giữ mọi con số khác.
:::

Các thanh nằm theo thứ tự độ dài, nên bức hình trông như một cơn lốc đứng trên mũi nhọn. Người ta gọi nó là vòi rồng. Chỉ cần nhìn một cái: nếu bạn có một buổi chiều rảnh để làm cho bảng cân đối này tốt hơn, hãy dành nó cho vải. Đừng đi tìm quãng đường chính xác của chiếc xe tải. Với 500 hay với 2000 km, tổng vẫn là 4,3 kg.

Vì sao các thanh khác nhau đến thế? Tổng gồm những mẩu cộng vào nhau. Một con số đầu vào làm kết quả dịch đi nhiều hay ít là tuỳ mẩu chứa nó lớn hay nhỏ. Hệ số của vải nằm trong 3,35 kg, nên 25 phần trăm của nó là 0,84. Hệ số của lưới điện nằm trong các lần giặt và trong máy sấy, cộng lại 0,82 kg, nên 25 phần trăm của nó là 0,21. Bạn đã có thể thấy thứ tự ấy mà không cần tính thêm, ở @fig:lca-by-parts.

## Hai thứ cùng lúc {#sec:lca-two-at-once}

Dạng đơn giản có một điểm mù. Giả sử máy sấy dùng gấp đôi mức chúng ta nghĩ. Như thế thêm 0,66 kg. Hoặc giả sử lưới điện có hệ số gấp đôi. Như thế thêm 0,82 kg. Còn nếu cả hai đều đúng? Tổng của hai phần thêm là 1,49 kg. Nhưng câu trả lời thật là 2,15 kg. Những kilôoát giờ mới của máy sấy bây giờ gặp hệ số mới, và hai lần hai là bốn.

Chuyện này xảy ra mỗi khi hai con số đầu vào *nhân* với nhau. Vì thế hãy đổi hai con số lớn nhất cùng lúc ít nhất một lần, nếu chúng đứng trong cùng một tích. Trong bảng của chúng ta, vải và lưới điện chỉ cộng vào nhau, nên ở đó mỗi lần một con số là đủ.

## Thanh dài, hay chưa biết rõ? {#sec:lca-lever}

Đổi mỗi con số đầu vào 25 phần trăm là một công cụ thô. Khối lượng của chiếc áo thì bất cứ cái cân nhà bếp nào cũng cho biết, chỉ sai chừng một phần trăm. Hệ số của vải đến từ một nghiên cứu cũ duy nhất, và nó có thể sai đến một nửa. Một con số đầu vào đáng để bạn bỏ thời gian khi có đủ hai điều. Nó phải *lớn*, và nó phải *chưa được biết rõ*.

Chúng ta biết rõ các con số đầu vào của mình đến đâu? Ở Vương quốc Anh, máy giặt và máy sấy trong nhà thật đã được đo: trung bình 0,54 kWh cho một lần giặt và 1,41 kWh cho một lượt máy sấy. Nhãn của chính những cái máy ấy đã hứa 1,07 và 3,60 kWh [@hes2014]. Cuộc khảo sát đưa ra hai lí do. Nhãn là cho một máy đầy, mà ngoài đời máy hiếm khi đầy. Và nhãn của máy giặt là cho 60 °C, trong khi phần lớn các lần giặt chạy ở 40 °C trở xuống. Giấy tờ của chính các hãng ghi 1,4 đến 2,1 kWh cho một lần chất đầy trong máy sấy có bơm nhiệt, và 4,5 đến 5,5 kWh trong máy làm nóng bằng dây đốt [@nea2024]. Đó cũng là những lời hứa, và không ai đo chúng trong một ngôi nhà. Vậy 0,50 kWh cho một kilôgam trong bảng của chúng ta có thể quá lớn, gấp đôi mức thật hoặc hơn, và cũng có thể quá nhỏ, thiếu chừng một phần ba.

## Một ngọn đồi thay cho một điểm {#sec:lca-hill}

Hãy thành thật và cho mỗi con số đầu vào một khoảng. Với vải, chúng tôi cho phép từ 0,7 đến 1,6 lần hệ số của nó; với việc giặt là 0,07 đến 0,14 kWh, và với máy sấy là 0,20 đến 0,65 kWh cho mỗi kilôgam. Phần các lần giặt kết thúc trong máy sấy có thể là bất cứ mức nào, từ không lần nào đến tất cả. Lưới điện có thể có 0,13 đến 0,25 kg. Các khoảng này cũng là lựa chọn của chúng tôi. Bây giờ một máy tính rút một con số từ mỗi khoảng, tính tổng, và làm như thế một nghìn lần.

::: figure fig:lca-range {fig=t3-10-range-not-a-point width=1}
Một nghìn bảng cân đối của một chiếc áo, do máy tính mô phỏng. Mỗi bảng có những con số đầu vào khác nhau trong các khoảng của chúng tôi. Cứ mười bảng thì chín bảng nằm trong phần sẫm.
:::

Cứ mười tổng thì chín nằm giữa 3,0 và 5,8 kg, và chính giữa là 4,4. Vậy chúng ta biết gì? "Khoảng bốn kilôgam, khó mà dưới ba hay trên sáu." Đó là một chữ số tin được. Ai in 4,26 cho người đọc mà không kèm những lời này thì đã in thêm hai chữ số chỉ là nhiễu. Trong chương này chúng tôi vẫn viết 4,26 chỉ để bạn theo được các phép tính.

Nhưng đừng vội trở thành người chẳng tin gì. Hai anh em không hỏi một chiếc áo được tính bao nhiêu. Họ hỏi *cái gì khác nhau* giữa dây phơi và máy sấy. Vải thì cả hai đều như nhau. Nếu hệ số của nó sai, nó sai cho cả hai người, và khi lấy hiệu thì nó triệt tiêu. Cái còn lại là máy sấy, 0,66 kg trên lưới điện này. Các khoảng của chúng tôi có nói gì đi nữa, máy sấy vẫn cộng thêm một phần còn dây phơi không cộng gì. Vậy một phép so sánh có thể chắc trong khi cả hai con số đều không chắc. Điều đó chỉ đúng khi hai bảng cân đối dùng chung các con số đầu vào, và đó là một lí do mạnh để tự làm cả hai, với cùng một cái bảng.

## Hai bảng cân đối cho một chiếc áo {#sec:lca-two-shirts}

::: example ex:lca-two-shirts (Ai đúng về chiếc áo?)
Ba bảng cân đối, mỗi bảng nói về một chiếc áo bông.

| Bảng cân đối | Từ đâu đến đâu | kg CO₂e |
| ------------------------------- | ---------------------------------- | ---: |
| của chúng tôi, hệ số năm 2025 | cánh đồng đến cửa hàng | 3,35 |
| một nghiên cứu năm 2021, áo 154 g [@schmutz2021] | cánh đồng đến chiếc áo đã xong | 3,0 |
| cũng nghiên cứu ấy | thêm 44 lần giặt, phơi trong không khí, điện của Thuỵ Sĩ | 3,7 |
| một nghiên cứu năm 2026, các nhà máy thông thường [@feichtinger2026] | chỉ việc làm ra áo | 5,5 đến 7,1 |

Con số cuối lớn gần gấp đôi con số đầu. Ai đã làm sai?

*Khoan trả lời.* Trước hết hãy hỏi cái gì khác nhau. Nghiên cứu năm 2021 mở cho mọi người, và các con số của nó nằm ngay trong đó. Với nghiên cứu năm 2026, chúng tôi chỉ đọc phần tóm tắt, nên với nó chúng tôi chỉ có thể hỏi.

*Có phải cùng một vật không?* Áo của chúng tôi nặng 150 g, áo của họ 154. Chúng tôi không biết khối lượng trong nghiên cứu năm 2026. Một chiếc áo 250 g sẽ giải thích được phần lớn khoảng cách.

*Có phải cùng một đường ranh giới không?* Đường của chúng tôi dừng ở cửa hàng. Nghiên cứu năm 2021 để quãng đường đến cửa hàng thành một bước riêng, và nó chưa đến 5 phần trăm.

*Có phải cùng một lưới điện không?* Một nhà máy kéo sợi bằng điện từ than được tính nhiều hơn một nhà máy dùng thuỷ điện. Nghiên cứu năm 2026 so sánh các nơi, và với những nhà máy hầu như không còn việc làm bằng tay, nó tìm ra 1,5 đến 3,8 kg.

*Có phải cùng một năm và cùng một cái bảng không?* Hệ số của chúng tôi cho quần áo là một hệ số cũ.

*Nhìn lại.* Không nhất thiết có ai sai. Khoảng rộng của các nghiên cứu cũng là một sự thật về áo: có chiếc làm ra với 2 kg, có chiếc với 7. "Một chiếc áo phông được tính bao nhiêu?" không có câu trả lời. "Chiếc *này*, từ nhà máy này, được tính bao nhiêu?" thì có, và với phần lớn áo thì không ai tra ra được.
:::

Nghiên cứu năm 2021 cũng hỏi người chủ chiếc áo có thể làm gì. Với cùng chiếc áo ấy, họ cho nó vào thùng rác sau 11 lần giặt thay vì 44. Để làm cùng một công việc, khi ấy cần bốn chiếc áo thay cho một chiếc, và tổng cho khí hậu tăng 261 phần trăm. Máy sấy thêm 8 phần trăm [@schmutz2021]. Đó là một chiếc áo khác, một nước khác và một nhóm khác. Thứ tự của các đòn bẩy thì đúng là thứ tự mà bạn đã tìm ra bằng bút chì.

## Không có đồng hồ đo nào cả {#sec:lca-no-meter}

::: remark rem:lca-model-not-meter (Kết quả được dựng bằng mô hình)
Một khối lượng thì *đo*, và cái cân cho mọi người nhìn vào đều thấy nó. Mức tiết kiệm nguyên tử thì *tính ra* từ một phương trình, và ai cũng tìm ra cùng một con số. Kết quả của một đánh giá vòng đời thì *dựng bằng mô hình*. Nó có được từ một công việc, một đường ranh giới, một cái bảng và một bộ hệ số mà ai đó đã chọn, và những lựa chọn khác cho một con số khác. Vì thế nó không bao giờ đứng một mình, thiếu những thứ ấy. Hai kết quả chỉ được so sánh khi chúng có cùng đơn vị, cùng đường ranh giới và cùng các hệ số.
:::

Vậy nó có vô giá trị không? Ngược lại. Một tấm bản đồ cũng không phải là mặt đất, và không ai muốn đi qua một thành phố lạ mà không có nó. Một bảng cân đối cho bạn thấy những mẩu lớn nằm ở đâu. Nhờ nó, bạn không phải lo lắng nhiều năm về chiếc xe tải, trong khi tấm vải vào thùng rác chỉ sau một mùa hè. Chỉ xin đừng dùng tấm bản đồ để đo.

::: figure fig:lca-check-lever {fig=t3-10-check-find-the-lever width=1}
Bốn con số đầu vào của một sản phẩm do chúng tôi đặt ra, với số kilôgam phụ thuộc vào mỗi con số và mức độ biết rõ của nó.
:::

::: check chk:lca-lever (Tự kiểm tra)
1. Bạn được đo cho tốt hơn *một* trong bốn con số đầu vào ở @fig:lca-check-lever. Bạn chọn con số nào, và vì sao không chọn P?
2. Hãy cho biết tổng kèm một khoảng thô, nếu cả bốn có thể sai về cùng một phía.
3. Một sản phẩm đối thủ có tổng 9,0 kg. Nó có thể tốt hơn không? Bạn sẽ làm gì trước khi in một câu trả lời?
:::
