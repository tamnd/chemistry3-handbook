---
title: Dẫn nhiệt và mật độ dòng nhiệt
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/index.md
source_hash: 4bea179d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cdc-opening-hand-on-a-door {fig=t2-03-opening-hand-on-a-door width=1}
Một lò nướng bị cắt đôi. Bên trái nóng đến mức chạm vào là bỏng da ngay. Bên phải có một bàn tay đặt trên cửa lò. Giữa hai bên chỉ có vài xentimét bông khoáng.
:::

Trong lò nướng là 200 °C. Một bàn tay đặt lên cửa lò chỉ thấy cửa âm ấm, không hơn (@fig:cdc-opening-hand-on-a-door). Giữa hai bên chỉ có một lớp bông khoáng dày bằng hai ngón tay. Một thứ mỏng như thế chặn được 180 độ bằng cách nào? Và nó phải dày bao nhiêu?

Trước khi làm lò, hãy lấy ba thứ đã nằm cả đêm trên bàn bếp: một cái thìa thép, một cái thìa gỗ và một tấm vải. Lần lượt chạm vào từng thứ. Thép thì lạnh, gỗ thì bình thường, vải thì ấm. Bây giờ đặt nhiệt kế lên từng thứ. Nó chỉ 20 °C, 20 °C và 20 °C (@fig:cdc-three-things).

::: figure fig:cdc-three-things {fig=t2-03-three-things-one-temperature width=1}
Ba thứ, một đêm trên cùng một cái bàn, một nhiệt độ. Bàn tay nói ba từ khác nhau. Vậy bàn tay không đo nhiệt độ của vật.
:::

Bàn tay bạn không sai. Nó có đo một thứ, và trong chương này bạn sẽ tìm ra đó là thứ gì. Câu trả lời không phải là nhiệt độ. Đó là lượng nhiệt đi qua mỗi mét vuông da của bạn trong mỗi giây.

::: figure fig:cdc-three-views-heat {fig=t2-03-three-views-heat width=1}
Cửa lò nhìn theo ba cách: điều bạn thấy, điều các nguyên tử làm, và nhiệt độ giảm dần từ trong ra ngoài. Mũi tên đỏ có gợn sóng là nhiệt.
:::

Quy tắc cho nhiệt này trông giống quy tắc cho đường ở Chương 1. Có cái gì đó giảm từ trái sang phải, và có cái gì đó đi xuống dốc (@fig:cdc-three-views-heat). Khi đã có quy tắc cho một lớp, bạn có thể xếp nhiều lớp thành hàng, uốn chúng quanh một cái ống, và hỏi phải bao lâu thì một vật mới ấm lên.

::: figure fig:cdc-look-here-first {fig=t2-03-look-here-first width=1}
Hãy nhìn vào đây trước. Một mặt nóng, một mặt lạnh, và một mũi tên. Dốc hơn thì nhiều nhiệt hơn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính lượng nhiệt đi qua một lớp phẳng;
- nói được bàn tay đo cái gì khi chạm vào một vật;
- cộng các lớp xếp thành hàng, và tìm ra lớp làm phần lớn công việc;
- vẽ nhiệt độ ở từng ranh giới trong một bức tường;
- tính phần nhiệt mà một cái ống để mất, và nói vì sao bọc càng dày thì phần được thêm càng ít;
- ước lượng một vật cần bao lâu để ấm đến tận giữa.

## Bạn đã sẵn sàng chưa?

1. Cần bao nhiêu jun để làm 1 kg nước ấm lên 1 K?
2. Đường cong nào có diện tích bên dưới tăng như một logarit?
3. Đường cần 16 phút để đi 1 mm trong nước yên. Nó cần bao lâu để đi 2 mm?

Đây là câu trả lời. Ở câu 1 là khoảng 4180 J. Ở câu 2 là đường cong $1/x$ (@sec:are-log). Ở câu 3 là lâu gấp bốn lần, 64 phút (@law:stw-clock). Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Nhiệt mà nhiệt kế nhìn thấy.** Muốn làm khối lượng $m$ ấm lên $\Delta T$ thì cần nhiệt lượng $mc_p\Delta T$ (@def:enf-sensible-heat). Nhiệt dung $c_p$ của nước là 4180 J/(kg K). Một kilôgam gạch hay kim loại cần ít hơn nhiều.

> **Logarit là một diện tích.** Diện tích dưới đường $1/x$ từ $a$ đến $b$ là $\ln(b/a)$. Chỉ tỉ số là quan trọng: từ 1 đến 2, diện tích bằng từ 5 đến 10.

## Chương này đứng ở đâu

Chương 1 có các phân tử đi xuống dốc nồng độ. Chương 2 có một sức đẩy đi xuống dốc tốc độ. Ở đây, nhiệt đi xuống dốc nhiệt độ. Đây là tấm thẻ thứ hai trong ba tấm thẻ có cùng một hình vẽ.

Có một điều chúng tôi cố ý để lại. Trong chương này, không khí sát tường là một lớp có con số cố định, lấy từ bảng. Chương 5 sẽ mở lớp ấy ra và tìm xem con số từ đâu mà có.

## Dự đoán

Một ngày mùa đông, trong phòng là 20 °C, ngoài trời là 0 °C. Cửa sổ có một lớp kính để mất 118 W qua mỗi mét vuông. Bạn lắp thêm một lớp kính thứ hai, giữa hai lớp có khe không khí đứng yên. Bây giờ cửa sổ mất bao nhiêu?

- 100 W
- 60 W
- 30 W

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:cdc-window.
