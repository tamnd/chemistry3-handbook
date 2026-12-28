---
title: Tấm thẻ thứ ba
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/01-the-third-card.md
source_hash: 7da6f4eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Si-rô chảy xuống theo cái thìa, cán thìa ấm lên, và đường leo dần lên trong cốc. Ba chuyện xảy ra trong một căn bếp, và ba người đã tìm ra ba quy tắc. Hãy viết các quy tắc lên ba tấm thẻ rồi đặt chúng cạnh nhau.

## Ba định luật cùng một kiểu {#sec:mfx-three-cards}

Mỗi tấm thẻ có bốn mục: *cái gì* đi qua lát mỏng, *độ dốc nào* đi với nó, vật liệu cho *con số nào*, và quy tắc (@fig:mfx-three-laws-side-by-side).

::: figure fig:mfx-three-laws-side-by-side {fig=t2-04-three-laws-side-by-side width=1}
Ba tấm thẻ cùng một cỡ. Động lượng, nhiệt và phân tử đi qua cùng một lát mỏng, mỗi thứ xuống dốc của mình. Chỉ có tên gọi là khác.
:::

- *Thẻ của Newton.* Một lớp chất lỏng nhanh kéo lớp chậm bên cạnh. Cái đi qua là động lượng, xuống dốc của tốc độ. Con số là độ nhớt (@law:vsc-newton).
- *Thẻ của Fourier.* Cái đi qua là nhiệt, xuống dốc của nhiệt độ. Con số là độ dẫn nhiệt (@law:cdc-fourier).
- *Thẻ của Fick.* Cái đi qua là phân tử, xuống dốc nồng độ của chúng. Con số là hệ số khuếch tán $D$ (@law:stw-fick).

Đây chỉ là một hình ảnh đẹp, hay còn có gì hơn thế? Hãy thử bằng con số. Đưa ba hệ số về cùng một đơn vị. Độ nhớt chia cho khối lượng riêng, độ dẫn nhiệt chia cho nhiệt dung của một mét khối, và $D$, tất cả đều có đơn vị m²/s. Vậy thứ nào cũng có đồng hồ của mình.

| Hệ số tính bằng 10⁻⁶ m²/s, ở 20 °C | trong không khí | trong nước |
| ----------------------------------- | ---: | ---: |
| động lượng | 15 | 1,0 |
| nhiệt | 21 | 0,14 |
| hơi nước trong không khí, oxygen trong nước | 24 | 0,002 |

Trong không khí, ba con số gần nhau. Lí do là chỉ có một loại khách đi đường mang cả ba thứ. Một phân tử khí bay một quãng tự do, mang theo động lượng, năng lượng và chính mình. Trong nước, các con số cách nhau rất xa. Ở đó động lượng và nhiệt đi từ phân tử này sang phân tử bên cạnh bằng một cú đẩy, và chẳng ai phải rời chỗ. Còn một phân tử muốn đi thì phải thoát ra khỏi cái lồng của nó.

Vậy các tấm thẻ có cùng một dạng trong mọi vật liệu. Chỉ trong chất khí chúng mới có những *con số* gần bằng nhau.

## Sự tương tự dừng ở đâu {#sec:mfx-analogy-ends}

::: figure fig:mfx-where-the-analogy-ends {fig=t2-04-where-the-analogy-ends width=1}
Những gì tấm thẻ thứ ba có mà hai tấm kia không có. Hai hàng cuối là việc của chương này.
:::

Có bốn điều khác (@fig:mfx-where-the-analogy-ends).

1. *Mỗi chất có một tấm thẻ riêng.* Ở mỗi chỗ, căn phòng có một nhiệt độ, nhưng nó có một nồng độ của nước, một của oxygen và một của carbon dioxide. Chất nào cũng có độ dốc riêng và $D$ riêng.
2. *Phân tử có thể phản ứng.* Khi ấy có thứ sinh ra hay mất đi ngay trong lát mỏng. Ở đây chúng ta bỏ chuyện này ra ngoài.
3. *Thứ đang đi chính là chất khí.* Nhiệt đi qua không khí đứng yên, còn không khí ở lại. Nhưng nếu phân tử rời một phía và đến phía kia thì khối khí đã bị dời chỗ.
4. *Nồng độ có thể nhảy.* Ở chỗ hai vật chạm nhau, chúng có cùng nhiệt độ. Ở chỗ không khí chạm nước, cả hai đều có carbon dioxide, nhưng nồng độ không bằng nhau.

## Được mang đi và tự đi {#sec:mfx-carried-and-walking}

Điều thứ ba cần một định luật dài hơn. Phân tử có thể qua một mặt bằng hai cách. Hoặc cả khối khí chuyển động và mang chúng theo, hoặc chúng tự đi bên trong khối khí.

::: figure fig:mfx-moving-stair {fig=t2-04-moving-stair width=1}
Người trên thang cuốn. Thang mang tất cả đi với cùng một tốc độ, và mỗi người còn tự bước thêm chút ít, lên hoặc xuống. Ai đứng ở trên đếm người thì đếm cả hai phần.
:::

Hãy nghĩ đến một cái thang cuốn (@fig:mfx-moving-stair). Thang đi lên với tốc độ $u$. Nếu trên mỗi mét có $c$ người đứng và không ai bước thì mỗi giây có $cu$ người lên đến nơi. Nếu họ còn bước lung tung không có đích thì có thêm phần thứ hai, và đó là phần của Fick.

::: law law:mfx-fick-full (Định luật Fick khi có dòng chảy) {lean="none: một định luật của tự nhiên, có giới hạn; hai phần được đếm riêng trong lời văn"}
Trong một hỗn hợp chuyển động với tốc độ $u$, mật độ dòng của một chất qua một mặt đứng yên có hai phần:
$$ J = c\,u \;-\; D\,\frac{\mathrm{d}c}{\mathrm{d}x} . $$ {#eq:mfx-fick-full}
Phần thứ nhất *được mang đi* và phần thứ hai *tự đi*. Ở đây $c\,u$ là của cả hỗn hợp, và $u$ là tốc độ trung bình của mọi phân tử trong đó. Định luật đúng cho hỗn hợp của hai chất ở cùng một nhiệt độ và cùng một áp suất.
:::

Bạn đã biết cả hai phần. Phần đầu là sự mang đi theo dòng chảy ở @def:stw-advection, phần sau là @eq:stw-fick. Cái mới là hai phần đứng trong một dòng và dùng chung một $u$. Nếu $u$ bằng không, bạn lại có định luật ngắn.

Phần nào lớn hơn? Với một lớp dày $L$, sự tự đi mang được khoảng $Dc/L$, còn dòng chảy mang được $cu$. Tỉ số của chúng là $uL/D$, tức là số Péclet ở @sec:stw-peclet.

::: example ex:mfx-draught (Luồng gió không ai nhận ra)
*Câu hỏi.* Hơi nước leo lên qua 5 cm không khí. Không khí được phép đi lên nhanh đến đâu thì dòng chảy mới mang được nhiều bằng sự tự đi?

Cho $uL/D = 1$ với $D = 2{,}4\times10^{-5}$ m²/s:
$$ u = \frac{D}{L} = \frac{\qty{2.4e-5}{m^2/s}}{\qty{0.05}{m}} = \qty{4.8e-4}{m/s} . $$
Đó là nửa milimét trong một giây, hay 1,7 m trong một giờ.

*Nhìn lại.* Phải từ khoảng 0,2 m/s trở lên bạn mới nhận ra luồng gió, tức là nhanh gấp bốn trăm lần. Vậy nói "không khí đứng yên" là nói rất mạnh. Trong phòng, câu ấy chỉ đúng ở chỗ có vách giữ cho không khí yên, như trong một cái cốc hẹp, hoặc ở chỗ quãng đường ngắn. Hãy nhớ điều này cho thí nghiệm.
:::

Số 0,2 m/s là số tròn của chúng tôi cho một bàn tay trong phòng. Ý chính không phụ thuộc vào nó.

::: check chk:the-third-card
1. Tấm thẻ nào có mục "mỗi chất một độ dốc", và vì sao hai tấm kia không cần mục ấy?
2. Một cái ống có nước chứa 2 mol/m³ muối, chỗ nào cũng như nhau. Nước chảy với tốc độ 0,5 m/s. Hai phần của @eq:mfx-fick-full bằng bao nhiêu?
3. Hơi nước tự đi lên qua 1 mm không khí. Không khí phải đi nhanh bao nhiêu thì mang được nhiều bằng sự tự đi?
4. Trong không khí, ba hệ số của bảng gần nhau, còn trong nước thì không. Hãy nêu lí do trong một câu.
:::
