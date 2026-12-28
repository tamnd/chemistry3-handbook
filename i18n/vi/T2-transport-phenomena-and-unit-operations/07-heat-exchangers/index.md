---
title: Thiết bị trao đổi nhiệt
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/index.md
source_hash: 3144ddfc
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hxr-opening-milk-plates {fig=t2-07-opening-milk-plates width=1}
Một chồng tấm thép mỏng trong nhà máy sữa, được cắt ra. Cứ cách một khe thì sữa nóng chảy xuống. Trong các khe ở giữa, sữa lạnh chảy lên. Hai dòng không bao giờ chạm nhau, vậy mà nhiệt độ của chúng đổi chỗ.
:::

Sữa lạnh 4 °C vào nhà máy. Nó phải nóng đến 74 °C trong vài giây, rồi lại phải lạnh. Làm ấm một kilôgam thêm 70 độ cần 273 kJ. Nhà máy nào xử lí một kilôgam mỗi giây thì cần một bộ đun 273 kW, và sau đó một bộ làm lạnh cũng lớn như thế. Nhưng nhà máy này chỉ trả tiền cho 27 kW (@fig:hxr-opening-milk-plates). Ai cho phần còn lại?

Chính là sữa. Phần sữa vừa mới nóng chảy ở một bên tấm thép mỏng. Ở bên kia là phần sữa còn đang lạnh. Phần thứ nhất cần được làm nguội, phần thứ hai cần được làm ấm. Trong một nhà máy tốt, 94 hoặc 95 % nhiệt quay về theo cách này [@tetrapakheat2026].

Chuyện này lạ hơn ta tưởng. Trộn sữa lạnh và sữa nóng bằng nhau thì được mức giữa, 39 °C. Còn ở đây, sữa lạnh đi ra với 67 °C, mà chưa bao giờ chạm vào thứ gì nóng hơn 74 °C. Trong chương này, bạn sẽ tìm ra làm sao một dòng vượt qua được mức giữa, muốn thế thì các tấm phải lớn bao nhiêu, và cái gì ngăn bạn lấy lại phần mười cuối cùng.

::: figure fig:hxr-three-views-exchanger {fig=t2-07-three-views-exchanger width=1}
Thiết bị trao đổi nhiệt dưới ba góc nhìn: điều bạn thấy, điều xảy ra ở một tấm, và hai nhiệt độ chạy thế nào dọc đường đi.
:::

Chương 3 có một bức vách với nhiệt độ cố định ở hai mặt. Ở đây cả hai bên đều chảy (@fig:hxr-three-views-exchanger). Vì thế nhiệt độ thay đổi dọc theo vách, và độ chênh giữa hai bên cũng thay đổi. Độ chênh ấy đẩy nhiệt đi. Cả chương này nói về việc giữ cho độ chênh ấy đừng tắt.

::: figure fig:hxr-look-here-first {fig=t2-07-look-here-first width=1}
Hãy nhìn vào đây trước. Một bức vách, một dòng nóng, một dòng lạnh. Chúng chạy ngược chiều nhau, và ở chỗ nào dòng nóng cũng nóng hơn một chút.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ cả hai nhiệt độ dọc theo vách, cho hai dòng chạy cùng chiều và cho hai dòng chạy ngược chiều;
- cộng các nhiệt trở của một bức vách nằm giữa hai chất lưu, và nói nhiệt trở nào đáng để bạn bỏ tiền;
- tìm diện tích của một thiết bị trao đổi nhiệt từ bốn nhiệt độ, và tìm nhiệt độ ở các đầu ra từ diện tích;
- nói một phần mười milimét cặn tốn bao nhiêu, và chọn ngày để rửa;
- tìm lượng nhiệt ít nhất mà một nhà máy có nhiều dòng phải mua, trước khi có ai vẽ một thiết bị nào.

## Bạn đã sẵn sàng chưa?

1. Một dòng nước 2 kg/s nguội từ 80 xuống 50 °C. Mỗi giây nó cho bao nhiêu nhiệt?
2. Ba lớp nối tiếp nhau có nhiệt trở 0,2; 0,1 và 0,7 m² K/kW. Lớp thứ ba lấy bao nhiêu phần của độ giảm?
3. Số nào có logarit bằng 2,30, nếu cơ số là e?

Đây là câu trả lời. Ở câu 1 là $2\times4{,}18\times30 = 251$ kW (@eq:enf-sensible). Ở câu 2 là 70 % (@thm:cdc-series). Ở câu 3 là 10 (@sec:are-log). Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Nhiệt của một dòng.** Một dòng có lưu lượng khối lượng $\dot m$ ấm lên $\Delta T$ thì mỗi giây nhận nhiệt $\dot Q = \dot m c_p\Delta T$. Chúng tôi viết $C = \dot mc_p$ và gọi nó là *dòng nhiệt ứng với một độ*, tính bằng kW/K. Một dòng 4 kW/K nhận 4 kW cho mỗi độ.

> **Các nhiệt trở nối tiếp.** Một lớp có nhiệt trở $d/\lambda$, và nhiệt trở của các lớp nối tiếp nhau thì cộng lại. Lớp có nhiệt trở lớn nhất lấy phần lớn nhất của độ giảm (@sec:cdc-series).

> **Cái màng.** Sát vách, mỗi chất lưu có một lớp mỏng hầu như không chuyển động. Nó giữ nhiệt lại như một lớp chất rắn. Nhiệt trở của nó là $1/h$. Với nước chảy nhanh trong ống, $h$ là vài nghìn W/(m² K), còn với không khí là 10 đến 100 [@wikipediaheattransfercoefficient2026]. Chương 5 nói về con số này. Ở đây ta coi như nó đã cho sẵn.

## Chương này đứng ở đâu

Chương 1 cho ta ý rằng mật độ dòng cần có độ dốc, và Chương 3 cho ta hàng nhiệt trở nối tiếp. Tập T1 có sổ sách của một thiết bị trao đổi nhiệt: dòng này cho bao nhiêu thì dòng kia nhận bấy nhiêu (@sec:enf-exchanger). Nó nói có bao nhiêu nhiệt đi qua khi bạn biết các nhiệt độ. Nó không nói bức vách phải lớn bao nhiêu. Đó là phần của chúng ta.

Ý về hai dòng chạy ngược chiều nhau lớn hơn chuyện nhiệt. Chương 8 giặt một tấm vải theo cách này (@sec:eqs-shirts). Các tháp và các màng ở những chương sau cũng vậy.

## Dự đoán

Bạn có nước nóng 60 °C và nước lạnh 20 °C, hai lượng bằng nhau. Chúng chạy qua nhau trong một thiết bị trao đổi nhiệt, ở giữa là một bức vách. Bạn được làm nó dài bao nhiêu tuỳ thích. Nước lạnh có thể đạt đến nhiệt độ cao nhất là bao nhiêu?

- 40 °C
- 50 °C
- gần 60 °C
- hơn 60 °C

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:hxr-against.
