---
title: Người ta tìm ra thứ tự bằng cách nào
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/05-how-the-order-was-found.md
source_hash: ad645b36
translator: agent:vi-2026-12
reviewed_by: ""
---

## Những vạch tối đến rồi đi {#sec:rsp-bands}

Làm sao có ai biết được tất cả những điều này? Các chất mang quá nhỏ để nhìn thấy, và chúng nằm trong một bức tường. Nhưng haem thì có màu. Một cytochrome rỗng và một cytochrome đầy nuốt những ánh sáng khác nhau.

::: figure fig:rsp-bands {fig=b2-10-bands-of-iron width=1}
Điều mà một cái kính quang phổ cho thấy. Ở trên, các cytochrome đầy: những vạch tối hẹp ở 550, khoảng 565 và 605 nm. Ở dưới, cytochrome *c* rỗng: một vạch rộng và mờ ở khoảng 530 nm. Vị trí của các vạch lấy từ nguồn, còn bề rộng và độ tối là do chúng tôi vẽ.
:::

Năm 1884, Charles MacMunn mô tả những vạch như thế trong mô của động vật. Phát hiện của ông bị hiểu sai, rồi bị quên đi [@wikipediakeilin2026]. Trong những năm 1920, David Keilin tìm thấy các vạch ấy một lần nữa. Trước đó ông làm việc với côn trùng và kí sinh trùng. Ông gọi các chất màu này là *cytochrome*, tức là màu của tế bào. Ông xếp loại chúng theo vị trí của cái vạch nằm xa nhất về phía đỏ: *a* ở 605 nm, *b* ở khoảng 565 nm, *c* ở 550 nm [@wikipediacytochrome2026]. Ngày nay chúng ta vẫn dùng các chữ cái của ông. (Dạng rỗng của cytochrome *c* có vạch ở 529 nm và không có gì sắc nét ở 550 [@sebastiani2025].)

Về sau ông kể lại mình đã nhìn ra các vạch ấy *để làm gì* như thế nào. Một hôm, ông có một ống huyền phù nấm men đặt trước kính quang phổ. Ông vừa lắc nó xong, và bốn cái vạch mà ông biết rất rõ lại không có ở đó. Ông định cất cái ống đi. Chưa kịp cất thì bốn vạch đột nhiên trở lại. Ông làm lại, rồi làm lại nữa. Mỗi lần lắc trong không khí thì các vạch biến mất, và để yên vài giây thì chúng lại hiện ra [@goldhor1966].

*Ông đã thấy điều gì?* Hãy nghĩ trước khi đọc tiếp. Lắc là đưa oxygen vào. Oxygen làm rỗng các cytochrome, và cytochrome rỗng không có vạch sắc nét. Rồi nấm men dùng hết oxygen. Nhiên liệu làm đầy lại các cytochrome, và các vạch trở về. Trong cái ống ấy, chuỗi hô hấp đang làm việc ngay trước mắt ông.

## Ba cách tìm một thứ tự {#sec:rsp-three-ways}

Vậy ta thấy được *rằng* các chất mang đầy lên rồi rỗng đi. Chúng đứng theo thứ tự nào? Có ba cách để tìm ra, và cuốn sách này chỉ dùng ba cách ấy.

**Từ các thế.** Đo thế của từng chất mang, rồi đặt chúng lên cái thang. Electron rơi từ con số thấp hơn đến con số cao hơn.

**Từ phần đã đầy trong một lúc chạy đều.** Để chuỗi chạy với nhiều nhiên liệu và đủ oxygen. Mỗi chất mang giờ đầy một phần, và phần ấy giữ nguyên. Gần nhiên liệu, các chất mang gần như đầy. Gần oxygen, chúng gần như rỗng.

**Từ một xung.** Bắt đầu với mọi chất mang đều đầy và không có oxygen. Cho một ít oxygen vào, rồi xem chất mang nào rỗng trước.

::: law law:rsp-order (Thứ tự của một chuỗi) {evidence=lab:rsp-who-stands-where lean="none: một quy tắc về một chuỗi đang làm việc, có các điều kiện ghi trong bài"}
Trong một chuỗi chất mang đang làm việc,

1. electron chỉ đi từ một chất mang sang chất mang kế tiếp nếu chất kế tiếp có thế *thực* cao hơn;
2. khi oxygen đến với một chuỗi đã đầy hoàn toàn, các chất mang bắt đầu rỗng đi lần lượt, và chất đứng cạnh oxygen là chất đầu tiên.
:::

Từ *thực* ở dòng thứ nhất là quan trọng. Trên bảng số, một chất mang có thể đứng cao hơn một chút so với bạn ở phía trước nó, mà chuỗi vẫn chạy. Tế bào dời các bậc thang nhờ phần đã đầy, @eq:nad-real-potential.

::: example ex:rsp-shares (Từ số vôn đến phần đã đầy)
Một chất mang một electron có $E^{\circ\prime}$ = +0,25 V. Phần đã đầy của nó lớn chừng nào khi thế thực của nó là +0,25 V, và khi thế thực cao hơn 61,5 mV? Lấy 37 °C.

*Lời giải.* Hãy viết ngược lại @eq:nad-real-potential. Với một electron, cứ mỗi bước 61,5 mV là tỉ số giữa rỗng và đầy tăng mười lần:
$$ \text{phần đã đầy} = \frac{1}{1 + 10^{(E - E^{\circ\prime})/\qty{61.5}{}\,\mathrm{mV}}} . $$ {#eq:rsp-share}
Ở +0,25 V, số mũ là 0, và phần đã đầy là 1/2. Cao hơn 61,5 mV thì số mũ là 1, và phần ấy là $1/(1 + 10) = 1/11$, tức 9 phần trăm.

*Kiểm tra.* Với 123 mV thì được 1/101, khoảng 1 phần trăm. Vậy phần đã đầy chỉ báo thế một cách rõ ràng khi ở gần $E^{\circ\prime}$. Một chất mang đầy đến 99 phần trăm có thể đứng ở bất kì đâu, xa phía trên.
:::

::: remark rem:rsp-shares-caution (Khi phần đã đầy đánh lừa ta)
Phần đã đầy do thế thực *và* do $E^{\circ\prime}$ riêng của chất mang quyết định. Vậy dọc theo chuỗi, các phần ấy không nhất thiết giảm đều. Nếu một chất mang có $E^{\circ\prime}$ cao khác thường, nó có thể đầy hơn bạn ở phía trước nó. Trong phần lớn các bảng số, phần đã đầy đúng là giảm dần về phía oxygen, và khi ấy chúng cho ta thứ tự rất nhanh. Người cẩn thận thì xem cả xung nữa.
:::

## Một xung oxygen {#sec:rsp-pulse}

Bây giờ đến lời dự đoán ở đầu chương. Chúng tôi đã viết một chương trình nhỏ cho nó. Trong đó có bốn chất mang xếp thành hàng, mỗi chất có chỗ cho một electron. Một electron nhảy sang chất mang kế tiếp nếu chất ấy rỗng. Các tốc độ là do chúng tôi đặt ra. Chúng tôi đã thử sáu bộ tốc độ khác. Các đường cong dời đi, nhưng thứ tự mà các chất mang bắt đầu giảm vẫn như cũ.

::: figure fig:rsp-oxygen-pulse {fig=b2-10-oxygen-pulse width=1 interactive=oxygen-pulse}
Một mô hình. Bốn chất mang đều đầy, và ở thời điểm 0 có một ít oxygen đi vào. Thời gian đếm bằng số bước nhảy trung bình. Vùng xám là lượng oxygen còn lại. Trên trang web, bạn chọn được thời điểm và lượng oxygen.
:::

Hãy đọc @fig:rsp-oxygen-pulse từ bên trái.

- *Haem cuối cùng* giảm trước tiên. Nó là chất chạm vào oxygen.
- Rồi cytochrome *c* giảm, rồi Q, và NAD giảm sau cùng và ít nhất. Chất nào cũng chỉ cho được khi chất kế tiếp có chỗ.
- Rồi một lúc lâu chẳng có gì thay đổi: đó là *lúc chạy đều*. Càng gần oxygen, chất mang càng rỗng.
- Ở khoảng 9, oxygen đã dùng hết. Giờ các chất mang đầy lại. Và chất nào đầy trước? Lại là haem cuối cùng! Nó không cho đi được nữa, mà các bạn phía trước vẫn cứ đẩy sang.

Bạn có đoán được nửa sau này không? Người ta rất dễ trượt chân mà nghĩ đến một cái ống được đổ đầy từ phía trước. Nhưng một chuỗi chất mang không phải là cái ống. Khi đầu cuối đóng lại, electron dồn ứ ở đầu cuối, như xe cộ dồn lại trước đèn đỏ.

Trong những năm 1940 và 1950, Britton Chance làm ra những dụng cụ theo kịp các thay đổi như thế trong một phần nhỏ của một giây. Ông trộn hai dòng chất lỏng rồi nhìn ánh sáng ở phía sau chỗ trộn [@wikipediachance2026]. Với một dụng cụ như vậy, ta nhìn được một xung oxygen chạy dọc theo chuỗi. Chúng tôi chưa mở các bài báo đầu tiên của ông, và phần ghi chú có nói điều đó.

::: check chk:rsp-order
@fig:rsp-check-order có ba chất mang K, L và M, sau khi một ít oxygen đi vào ở thời điểm 0. Các đường cong là một mô hình.

1. Chất mang nào đứng cạnh oxygen, và chất nào đứng cạnh nhiên liệu?
2. Oxygen dùng hết ở thời điểm nào?
3. Trong lúc chạy đều, bạn chờ đợi chất mang nào có thế thực cao nhất?
:::

::: figure fig:rsp-check-order {fig=b2-10-check-order width=1}
Dành cho @chk:rsp-order. Phần đã đầy của ba chất mang.
:::

## Những cách này không cho thấy điều gì {#sec:rsp-not-shown}

Chúng cho một thứ tự theo *thời gian* và theo *số vôn*. Chúng không nói các chất mang nào nằm trong cùng một cỗ máy. Muốn biết điều ấy, người ta đã phải tháo bức tường ra từng mảnh, và ngày nay thì nhìn các mảnh bằng tia X và bằng electron. Chúng không nói một cỗ máy nâng H⁺ bằng cách nào. Và chúng mù trước những chất mang không có màu riêng.

Chúng cũng không cho thấy *vì sao* bức tường quan trọng. Suốt nhiều năm, người ta biết cả dãy chất mang mà không biết cú rơi dùng để làm gì. Đó là chuyện của chương sau.
