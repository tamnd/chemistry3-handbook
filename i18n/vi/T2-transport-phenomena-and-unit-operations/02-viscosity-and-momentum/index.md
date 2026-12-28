---
title: Độ nhớt và động lượng
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/index.md
source_hash: d01e5a2d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:vsc-opening-two-spoons {fig=t2-02-opening-two-spoons width=1}
Hai cái thìa được nhấc lên cùng một lúc, một cái từ nước và một cái từ si-rô. Các thời gian là chúng tôi đoán cho một căn bếp. Điều đáng để ý là cái nào trước, cái nào sau.
:::

Hãy nhấc hai cái thìa lên cùng một lúc, một cái từ cốc nước và một cái từ hũ si-rô. Sau một giây, cái thứ nhất đã gần như sạch. Cái thứ hai thả xuống một sợi dài, rồi từng giọt, giọt sau đến muộn hơn giọt trước. Rồi dường như không còn gì xảy ra nữa, thế mà thìa vẫn bóng. Bây giờ mà đặt nó xuống thì trên bàn sẽ có một vết dính (@fig:vsc-opening-two-spoons).

Trọng lượng kéo cả hai chất lỏng xuống, và kéo si-rô còn mạnh hơn nước một chút. Vậy sao si-rô rời thìa chậm thế? Và sao chút cuối cùng dường như chẳng bao giờ đi hẳn?

::: figure fig:vsc-three-views-viscosity {fig=t2-02-three-views-viscosity width=1}
Si-rô trên thìa, nhìn theo ba cách: sợi si-rô mà bạn thấy, các lớp có phân tử chạy từ lớp này sang lớp kia, và đường cong của tốc độ.
:::

Câu trả lời lại là một mật độ dòng. Si-rô sát kim loại thì đứng yên. Si-rô ở xa kim loại thì chuyển động. Ở giữa là các lớp, và các phân tử đi từ lớp này sang lớp bên cạnh, mang theo tốc độ của mình (@fig:vsc-three-views-viscosity). Thứ đi qua các lớp không phải là đường, cũng không phải là nhiệt. Đó là động lượng, tích của khối lượng và tốc độ.

::: figure fig:vsc-look-here-first {fig=t2-02-look-here-first width=1}
Hãy nhìn vào đây trước. Hai tấm phẳng, một khe, và một mũi tên cho thứ đi qua khe. Màng trên tường, ống nước và hạt cát đều là hình này, chỉ khác dáng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm độ nhớt của một chất lỏng từ một lực, từ một dòng chảy hoặc từ một chiếc đồng hồ;
- cắt một lát mỏng trong màng hoặc trong ống, viết cân bằng cho nó, rồi tìm ra đường cong của tốc độ;
- nói được ống hẹp đi một nửa thì mất bao nhiêu nước, không cần máy tính;
- nói được một hạt chìm nhanh đến đâu, và khi nào thì công thức ấy sai;
- kể tên ba chất lỏng không theo định luật đơn giản, và đọc được đường cong của chúng.

## Bạn đã sẵn sàng chưa?

1. Một lực 3 N ép lên một hình vuông 10 cm × 10 cm. Áp suất là bao nhiêu pascal?
2. Một quả bóng 0,2 kg bay với tốc độ 5 m/s. Động lượng của nó là bao nhiêu? Một quả bóng khác làm nó dừng lại trong 0,1 s. Lực trung bình là bao nhiêu?
3. Diện tích dưới đường thẳng $y = 6x$, từ $x = 0$ đến $x = 2$, là bao nhiêu?

Đây là câu trả lời. Ở câu 1 là $3/0{,}010 = 300$ Pa. Ở câu 2, động lượng là 1 kg m/s và lực là 10 N. Ở câu 3 là một hình tam giác có diện tích 12. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Lực làm động lượng thay đổi.** Động lượng của một vật là khối lượng nhân với tốc độ, và có hướng. Lực 1 N làm động lượng thay đổi 1 kg m/s trong mỗi giây. Vậy một newton là một kilôgam mét trên giây, trong mỗi giây. Hãy đọc câu này hai lần. Cả chương dựa vào nó.

> **Áp suất là lực trên mỗi đơn vị diện tích,** vuông góc với mặt ấy. Một pascal là một newton trên một mét vuông. Cột nước cao 10 cm ép xuống với khoảng 1000 Pa.

> **Lát mỏng.** Chương 1 đã cắt một lát mỏng trong cốc nước. Thứ gì đi vào mà không đi ra thì ở lại bên trong. Khi đường phân bố không thay đổi nữa, phần vào và phần ra bằng nhau.

## Chương này đứng ở đâu

Chương 1 nói về các phân tử tự mang chính mình đi. Ở đây chúng mang tốc độ của mình đi. Chương 3 có cùng hình vẽ ấy cho nhiệt. Ba định luật có chung một dạng, và @sec:vsc-the-law đặt chúng lên một tấm thẻ, với một ô còn để trống đến lúc đó. Bơm và ống dài thì ở Chương 6. Dòng chảy trở nên rối thì chuyện gì xảy ra, Chương 5 sẽ nói.

## Dự đoán

Người ta thay một ống nước bằng ống có *đường kính bằng một nửa*. Độ dài và áp suất vẫn thế. Trong cả hai ống nước đều chảy êm. Bây giờ nước ra được bao nhiêu so với trước?

- một nửa
- một phần tư
- một phần tám
- một phần mười sáu

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:vsc-half-the-width.
