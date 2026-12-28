---
title: Quả cầu và lò xo
source: content/Q2-computational-chemistry/09-balls-and-springs/index.md
source_hash: "689ce2b5"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đặt 108 quả cầu vào một cái hộp, xếp ngay ngắn, rồi đẩy nhẹ từng quả. Không quả cầu nào có bộ óc, và không có quy tắc nào bảo "hãy làm chất lỏng". Chỉ có một quy tắc duy nhất: mỗi cặp hút nhau khi hơi xa nhau, và đẩy nhau khi quá gần. Bạn chờ mười picô giây. Trong thời gian ấy ánh sáng đi được ba milimet. Bạn tìm thấy gì trong hộp?

::: figure fig:spr-opening {fig=q2-09-opening-108-balls width=1}
Cùng 108 quả cầu, do máy tính ra. Bên trái: lúc đầu, ở các chỗ của một tinh thể. Bên phải: mười picô giây sau. Giữa hai hình không có gì khác ngoài quy tắc cho một cặp, được hỏi đi hỏi lại.
:::

Trật tự ngay ngắn của @fig:spr-opening đã mất. Nếu bạn đếm láng giềng của một quả cầu, bạn thấy khoảng mười hai quả ở gần nó, rồi một khoảng vắng, rồi một lớp thứ hai. Chương 11 của Tập P6 có một đường cong như thế, lấy từ argon *đo được*. Vậy là một quy tắc chỉ có hai con số đã làm ra một thứ trông giống chất lỏng.

Trong cái hộp này không có electron. Ở các chương trước, một chương trình đi tìm năng lượng của các electron tại từng hình dạng. Ở đây ai đó đã vẽ sẵn đường cong, và các quả cầu đi theo nó. Nhờ vậy phép tính rẻ hơn khoảng một triệu lần. Nó cũng lấy đi một điều gì đó, và một phần khá lớn của chương này nói về cái đã mất.

::: figure fig:spr-three-views {fig=q2-09-three-views-liquid-argon width=1}
Ba cách nhìn cùng một thứ. Bên trái: một chất lỏng lạnh trong bình thuỷ tinh, hình vẽ. Ở giữa: vài nguyên tử của nó, coi là quả cầu, tại một khoảnh khắc, hình vẽ. Bên phải: năng lượng của hai quả cầu theo khoảng cách, đường cong của cặp argon lấy từ Tập P6, Chương 10.
:::

Cái bạn thấy trong bình, cái các quả cầu làm và cái quy tắc nói là ba điều khác nhau (@fig:spr-three-views). Máy tính chỉ làm việc với điều thứ ba. Nó cho bạn điều thứ hai, và bạn so điều ấy với điều thứ nhất. Đừng lẫn lộn chúng: *quả cầu không phải là nguyên tử, và lò xo không phải là liên kết.* Cả hai đều là kết quả của phép khớp, mà phép khớp thì tốt ở chỗ nó đã được khớp.

## Mục tiêu

Sau chương này bạn có thể:

- gọi tên các số hạng của một trường lực, và nói mỗi số hạng tốn bao nhiêu trong một hình dạng;
- khớp phần xoắn của một liên kết với một đường cong tính được;
- nói vì sao một lò xo giữa hai nguyên tử không bao giờ cho thấy được một phản ứng;
- dời hai quả cầu bằng tay, từng bước một;
- chọn một bước thời gian, và chứng tỏ rằng nó đủ ngắn;
- so một cái hộp nhỏ với một chất lỏng đo được, và nói vì sao đây mới chỉ là bước khởi đầu.

## Bạn đã sẵn sàng chưa?

1. Bạn biết năng lượng của một quả cầu ở từng chỗ. Làm sao có được lực tác dụng lên nó?
2. Năng lượng của hai nguyên tử argon phụ thuộc vào khoảng cách của chúng ra sao?
3. $g(r)$ của một chất lỏng bằng 3 ở một khoảng cách nào đó nghĩa là gì?
4. Một chương trình đi tới trong thời gian bằng những bước ngắn. Chuyện gì xảy ra khi các bước quá dài?
5. Một chương trình dùng số ngẫu nhiên và một hạt giống. Bạn được gì khi chạy lại nó với cùng hạt giống?
6. Butane nghỉ ở hai hình dạng nào, và hình nào thấp hơn?

Các câu trả lời: lực là độ dốc mang dấu trừ, nên nó chỉ xuống dốc (Chương 4). Một bức tường dốc đứng, rồi một thung lũng, rồi gần như bằng không (@def:vir-pair-potential, @eq:vir-smooth). Ở đó có số nguyên tử gấp ba lần so với khi đặt ngẫu nhiên (@def:rdf-g, @sec:rdf-read). Một sai số nhỏ bị ném trả lại lớn hơn mỗi lần, cho đến khi lần chạy hỏng (@der:mny-longest-step). Lại đúng những con số ấy (@def:rnd-seed). Anti và gauche, và anti thấp hơn (@fig:trn-butane-curve).

## Dự đoán

Các quả cầu đi bằng những bước ngắn. Sau mỗi bước, một chương trình cộng năng lượng của các cặp với năng lượng chuyển động. Không ai chạm vào hộp, nên tổng ấy phải giữ nguyên. Nó không giữ nguyên đến chữ số cuối cùng, vì mỗi bước phạm một sai số nhỏ. Bây giờ bạn làm bước dài gấp đôi. Sai số của tổng giữ nguyên, lớn gấp hai, hay lớn gấp bốn? Hãy viết câu trả lời của bạn kèm một lí do. Mục 5 có con số.
