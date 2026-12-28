---
title: "title: Hai tấm gương"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/01-two-mirrors.md
source_hash: 75c8cd25
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu với một màu. Chưa phải với ngọn đèn, và chưa phải với một phổ. Biết một màu làm gì trong máy này rồi thì phần còn lại chỉ là phép cộng.

## Một chùm sáng thành hai {#sec:ift-one-beam}

::: figure fig:ift-three-views {fig=a3-07-three-views-interferogram width=1}
Cùng một lúc, nhìn theo ba cách: một tấm gương đã dời đi, hai sóng gặp nhau, và một điểm trên một đường cong.
:::

Một chùm sáng rọi vào một tấm mỏng đặt nghiêng trên đường đi. Tấm ấy cho một nửa ánh sáng đi qua và hắt nửa kia sang bên, như tấm kính của một tủ hàng: bạn vừa thấy những chiếc áo ở phía sau, vừa thấy mặt mình trong đó. Mỗi nửa chạy tới một tấm gương rồi quay về. Hai nửa gặp lại nhau ở tấm mỏng. Tấm này gọi là tấm tách chùm.

::: figure fig:ift-beam-splits {fig=a3-07-beam-splits width=1}
Bên trái, lượt đi. Bên phải, lượt về. Những gì gặp nhau ở tấm tách chùm sẽ đi tiếp tới hai nơi: tới đầu dò, và về lại ngọn đèn.
:::

Hãy nhìn nửa bên phải của @fig:ift-beam-splits, vì phần lớn các hình vẽ bỏ sót một điều ở đây. Trên đường về, mỗi nửa gặp tấm tách chùm lần thứ hai, và lại bị tách lần thứ hai. Vậy có hai lối ra. Một lối dẫn tới đầu dò. Lối kia dẫn về nơi ánh sáng đã xuất phát.

Nếu hai sóng đến đầu dò đúng nhịp với nhau thì chúng cộng lại, và ở đó sáng. Nếu một sóng chậm nửa bước sóng thì đỉnh gặp hõm, và ở đó tối. Khi tối thì ánh sáng đi đâu? Nó không biến mất. Nó về lại ngọn đèn, tất cả. Đầu dò được bao nhiêu thì ngọn đèn mất bấy nhiêu, và ngược lại. Tính trung bình trên một quãng dời dài, mỗi bên được một nửa. Hãy nhớ lấy con số một nửa này, vì ta sẽ phải trả giá cho nó ở @sec:ift-all-at-once.

::: definition def:ift-interferometer (Giao thoa kế) {lean="none: một định nghĩa"}
**Giao thoa kế** là một máy cho ánh sáng đi theo hai đường rồi cho hai phần gặp lại nhau, sao cho độ sáng tuỳ vào chỗ chênh lệch giữa hai đường. Chỗ chênh lệch ấy là *hiệu đường đi* $\delta$. Nếu một trong hai gương lùi lại một quãng $d$ thì ánh sáng đi quãng ấy cả lượt đi lẫn lượt về, và

$$\delta = 2d.$$
:::

Quên thừa số 2 là lỗi hay gặp nhất của chương này. Gương đi 1 cm, còn ánh sáng đi thêm 2 cm. Hãy nghĩ đến một người đi tới bức tường rồi quay về. Dời bức tường ra xa một bước, và người ấy phải đi thêm hai bước.

(Trong một chương về nam châm, $\delta$ là độ chuyển dịch hoá học, và ở @sec:ift-area cũng thế. Tập F5 gọi hiệu đường đi là $x$. Số đại lượng nhiều hơn số chữ cái.)

## Một màu viết ra cái gì {#sec:ift-one-colour}

Bây giờ hãy cho gương trượt đi, chậm và đều, với ánh sáng 10 µm. Lúc đầu hai đường dài bằng nhau: sáng. Gương đi 2,5 µm. Một sóng chậm 5 µm, tức nửa bước sóng: tối. Gương đi tiếp tới 5 µm: chậm trọn một bước sóng, và lại sáng. Đầu dò lên rồi xuống, lên rồi xuống.

::: figure fig:ift-one-colour {fig=a3-07-one-colour-one-wave width=1}
Ánh sáng 10 µm trên đầu dò. Dưới đường cong có hai thang đo: hiệu đường đi, và một nửa của nó, tức là vị trí của gương.
:::

::: law law:ift-one-colour (Một màu viết một sóng) {lean="none: một định luật về ánh sáng; phần toán của nó là der:ift-one-colour"}
Ánh sáng một màu, có $\tilde\nu$ sóng trong một xentimét, cho đầu dò độ sáng

$$I(\delta) = \frac{I_0}{2}\,\bigl(1 + \cos 2\pi\tilde\nu\delta\bigr),$$ {#eq:ift-one-colour}

trong đó $\delta$ là hiệu đường đi tính bằng xentimét, và $I_0$ là độ sáng tại $\delta = 0$.
:::

Hãy đọc nó như một câu nói. $\tilde\nu\delta$ là số bước sóng mà một chùm bị chậm. Nếu đó là một số nguyên thì cosin bằng 1 và toàn bộ ánh sáng đến nơi. Nếu đó là một số nguyên cộng một nửa thì cosin bằng $-1$ và không có gì đến cả. Ở giữa thì độ sáng đi êm từ chỗ này sang chỗ kia.

::: derivation der:ift-one-colour (Từ hai dao động đến một độ sáng) {lean="none: lượng giác sơ cấp trong lời văn"}
*Bước 1: hai dao động.* Tại đầu dò, một nửa ánh sáng dao động như $\cos\omega t$, còn nửa kia đến chậm và dao động như $\cos(\omega t - \varphi)$. Chậm trọn một bước sóng là một vòng đầy, nên $\varphi = 2\pi\tilde\nu\delta$.

*Bước 2: cộng lại.* Quy tắc cho tổng của hai cosin cho

$$\cos\omega t + \cos(\omega t - \varphi) = 2\cos\tfrac{\varphi}{2}\,\cos\bigl(\omega t - \tfrac{\varphi}{2}\bigr).$$

Đây lại là một dao động, nhanh như trước. Chỉ có độ cao thay đổi: nó là $2\cos\frac{\varphi}{2}$.

*Bước 3: từ dao động sang ánh sáng.* Năng lượng của một sóng tỉ lệ với bình phương độ cao của nó. Vậy độ sáng tỉ lệ với $4\cos^2\frac{\varphi}{2}$, và đó chính là $2\,(1 + \cos\varphi)$.

*Bước 4: chọn thang.* Tại $\varphi = 0$ dấu ngoặc bằng 2, và ta đã gọi độ sáng này là $I_0$. Vậy $I = \frac{I_0}{2}(1 + \cos\varphi)$.

*Ta đã dùng điều gì:* hai nửa mạnh như nhau. Nếu không như nhau thì những chỗ tối còn giữ một ít ánh sáng, nhưng sóng vẫn có độ dài ấy.
:::

Có hơi lạ không? Ánh sáng hồng ngoại 10 µm dao động 30 triệu triệu lần trong một giây, và không đầu dò nào theo kịp. Nhưng tấm gương biến dao động ấy thành một thứ chậm. Nếu gương trượt 1 mm trong một giây thì hiệu đường đi tăng 2 mm, và đầu dò lên xuống 200 lần trong giây ấy. Đó là một tiếng ù trầm, micrô nào cũng theo kịp.

Và tiếng ù vẫn nhớ màu của mình. Ánh sáng 5 µm thì cho 400 lần trong cùng thời gian. Vậy máy này không tách riêng các màu. Nó cho mỗi màu một *âm* khác nhau.

::: figure fig:ift-mirror-by-hand {fig=a3-07-mirror-by-hand width=1 interactive=mirror-by-hand}
Gương ở 1,25 µm. Ánh sáng 10 µm về chậm một phần tư bước sóng, và một nửa ánh sáng đến nơi. Trong hình động, bạn đẩy gương và chọn bước sóng.
:::

::: pitfall pit:ift-bright-again (Sáng lại chưa phải là về lại chỗ cũ)
Khi hiệu đường đi là 10, 20 và 30 µm thì cũng sáng như ở vạch 0. Đầu dò không nói được cho bạn biết đó là chỗ nào trong các chỗ ấy. Với chỉ một màu, giao thoa kế không biết vạch 0 của mình nằm ở đâu. Ở @sec:ift-flash bạn sẽ thấy ngọn đèn với nhiều màu của nó giúp ta ra sao.
:::

::: figure fig:ift-check-half {fig=a3-07-check-half-a-wave width=1}
Ba vị trí của gương. Ánh sáng có bước sóng 8 µm.
:::

::: check chk:ift-half
Hãy nhìn @fig:ift-check-half. Ở vạch 0, hai đường dài bằng nhau.

1. Hiệu đường đi ở A, B và C là bao nhiêu?
2. Ở mỗi chỗ ấy sáng hay tối?
3. Bây giờ ánh sáng là 16 µm. Những câu trả lời nào thay đổi?
4. Với 8 µm, gương phải đứng ở đâu để có một nửa của ánh sáng đầy đủ? Hãy cho vị trí gần vạch 0 nhất.
:::
