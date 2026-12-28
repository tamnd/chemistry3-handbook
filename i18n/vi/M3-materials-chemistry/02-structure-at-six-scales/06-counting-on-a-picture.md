---
title: Đếm trên một bức ảnh
source: content/M3-materials-chemistry/02-structure-at-six-scales/06-counting-on-a-picture.md
source_hash: c25fdc4e
translator: agent:vi-2026-12
reviewed_by: ""
---
"Khoảng một phần ba là tối." Hai người nhìn cùng một bức ảnh, một người nói một phần tư, người kia nói một nửa. Mắt ước lượng diện tích rất kém. Nhưng mắt biết đếm, và một số đếm có thể đổi thành một tỉ lệ.

## Điểm thay cho diện tích {#sec:spo-points}

Hãy đặt một lưới điểm lên bức ảnh. Với mỗi điểm chỉ hỏi một câu: nó có trúng pha tối hay không? Rồi đếm các điểm trúng.

::: figure fig:spo-grid-on-a-picture {fig=m3-02-grid-on-a-picture width=1}
Một trăm điểm trên bức ảnh có hai pha. Những điểm trúng pha tối có một vòng tròn. Đếm chúng, và bạn có ngay tỉ lệ tính bằng phần trăm.
:::

::: law law:spo-points (Điểm, diện tích và thể tích) {lean="none: lập luận về các giá trị trung bình, nêu trong phần chữ"}
Với một mặt cắt và những điểm được đặt mà không lựa chọn, tỉ lệ điểm trúng một pha, tính trung bình, chính là tỉ lệ thể tích của pha ấy:
$$ \frac{\text{số điểm trúng}}{\text{số điểm}} \;\approx\; \frac{\text{diện tích của pha}}{\text{diện tích bức ảnh}} \;\approx\; \frac{\text{thể tích của pha}}{\text{thể tích của miếng}} . $$ {#eq:spo-points}
:::

Vì sao như vậy? Hãy đi hai bước.

*Từ điểm đến diện tích.* Hãy ném một điểm lên bức ảnh mà không nhìn. Xác suất để nó trúng pha tối bằng tỉ lệ diện tích của phần tối. Với một trăm điểm, tỉ lệ điểm trúng đến gần xác suất này.

*Từ diện tích đến thể tích.* Hãy tưởng tượng cắt miếng vật liệu thành những lát mỏng, như một ổ bánh mì. Thể tích tối trong một lát bằng diện tích tối nhân với bề dày. Cộng tất cả các lát lại. Vậy tỉ lệ thể tích của phần tối là trung bình các tỉ lệ diện tích trên mọi mặt cắt. Một mặt cắt là một mẫu lấy từ trung bình ấy. Quy tắc về diện tích mang tên nhà địa chất người Pháp Achille Delesse, sống ở thế kỉ mười chín [@wikipediadelesse2026].

Mấy chữ "không lựa chọn" là điều cốt yếu ở đây. Ai chụp chỗ đẹp nhất thì đo được chỗ đẹp nhất.

## Một số đếm chắc đến mức nào? {#sec:spo-how-sure}

Một trăm điểm là một trăm lần tung một đồng xu có xác suất $P$ rơi về phía tối. Bạn đã biết độ xê dịch của số đếm như thế từ F1 (@eq:cha-spread). Viết thành tỉ lệ, nó là
$$ s = \sqrt{\frac{P(1-P)}{n}} . $$ {#eq:spo-count-error}

::: example ex:spo-count (Hai mươi tám điểm trúng)
*Cho biết.* 28 trong 100 điểm trúng pha tối.

*Sai số.* $s = \sqrt{0{,}28\times0{,}72/100} = 0{,}045$. Vậy tỉ lệ là $28 \pm 4{,}5$ phần trăm. Cứ ba lần thì hai lần giá trị đúng nằm trong khoảng này.

*Muốn tốt hơn?* Với 400 điểm, cùng tỉ lệ ấy có sai số $\pm 2{,}2$ phần trăm. Công gấp bốn thì sai số còn một nửa.

*Nhìn lại.* Mười phút đầu dạy bạn nhiều nhất. Sau đó, mỗi chữ số thêm vào tốn công gấp một trăm lần chữ số trước.
:::

::: figure fig:spo-error-shrinks {fig=m3-02-error-shrinks-with-points width=1}
Sai số của tỉ lệ 28 phần trăm theo số điểm, tính ra. Cả hai trục chia theo luỹ thừa của mười.
:::

Công thức này cần hai lời chú. Lưới đều cho kết quả tốt hơn các điểm ném ngẫu nhiên, vì nó không thể bỏ sót một góc nào. Với hình mẫu trong bài thực hành của chúng ta, nó làm sai số còn một nửa. Nhưng không lưới nào tốt hơn được bức ảnh. Nếu ảnh chỉ có mười hạt tối, thì một triệu điểm cho bạn biết hết về *mười hạt này* và rất ít về cả miếng. Khi đó bạn cần thêm ảnh chứ không cần thêm điểm.

## Một đường thẳng cắt qua {#sec:spo-line}

Điểm cho biết nhiều hay ít. Còn hình mẫu *mịn* đến mức nào thì một đường thẳng cho biết. Hãy vẽ một đường thẳng qua lưới biên giới và đếm xem nó cắt biên giới bao nhiêu lần. Độ dài của đường chia cho số lần cắt là *độ dài cắt trung bình* $\ell$. Đó là số đo thường dùng cho cỡ hạt.

::: figure fig:spo-line-that-cuts {fig=m3-02-line-that-cuts width=1}
Một đường thẳng 400 µm vạch qua lưới biên giới. Đếm số lần cắt rồi chia.
:::

Cũng số đếm ấy cho ta diện tích của biên giới, và đây là một điều kì diệu nho nhỏ. Gọi $S$ là diện tích biên giới trong mỗi đơn vị thể tích. Trên mỗi đơn vị độ dài, một đường thẳng dài đi qua chất rắn gặp
$$ \frac{1}{\ell} = \frac{S}{2}, \qquad\text{nên}\qquad S = \frac{2}{\ell} $$ {#eq:spo-line-area}
biên giới. Thừa số một nửa đến từ độ nghiêng. Với đường thẳng, một mảnh biên giới nhỏ chỉ lớn bằng cái bóng của nó khi nhìn dọc theo đường ấy, và lấy trung bình trên mọi hướng thì cái bóng bằng một nửa diện tích.

Với các hình lập phương của chúng ta, $S$ là $3/d$, nên $\ell = 2d/3$. Đường thẳng cho một độ dài ngắn hơn cạnh, vì nó thường chỉ cắt qua một góc. Độ dài trên bức ảnh là một số đo, và nó không phải là bề rộng thật của vật nào cả.

## Mặt cắt phẳng che mất điều gì {#sec:spo-flat-cut-hides}

Hãy cắt một quả cam ở chỗ lệch khỏi tâm. Mặt tròn vừa cắt nhỏ hơn quả cam. Điều ấy cũng xảy ra với mỗi hạt và mỗi lỗ rỗng khi ai đó cắt một miếng vật liệu rồi đánh bóng.

::: figure fig:spo-flat-cut-hides {fig=m3-02-flat-cut-hides width=1}
Những quả bóng cùng một cỡ và một mặt cắt phẳng. Các hình tròn trên mặt cắt có nhiều cỡ, và không hình nào lớn hơn quả bóng.
:::

Vậy những hình tròn nhiều cỡ không chứng tỏ rằng các quả bóng có nhiều cỡ. Với những quả bóng có *cùng* bán kính, cắt ở chỗ bất kì, các hình tròn có bán kính trung bình bằng 0,79 bán kính thật, và cứ bảy hình thì có một hình chưa được một nửa.

Tệ hơn nữa, mặt cắt có thể nói sai về hình dạng. Một vạch trên mặt cắt có thể là một cái kim, và cũng có thể là một phiến mỏng nhìn từ cạnh. Trong thép tôi, người ta thấy những vệt mảnh và suốt nhiều năm gọi chúng là kim. Thật ra chúng là những phiến [@wikipediastereology2026]. Mặt cắt hầu như không bao giờ đi dọc theo một cái kim. Gần như lúc nào cái kim cũng hiện ra thành một chấm. Vậy một bức ảnh đầy những vệt có nghĩa là phiến.

::: check chk:counting-on-a-picture
1. Một lưới 50 điểm có 10 điểm trúng. Tỉ lệ và sai số của nó là bao nhiêu?
2. Một đường thẳng 1,0 mm cắt 25 biên giới. Độ dài cắt trung bình là bao nhiêu, và trong một milimét khối có bao nhiêu biên giới?
3. Mọi đốm tối trên một mặt cắt đều là chấm tròn cùng một cỡ. Vì sao pha tối khó có thể là những quả bóng? Nó có thể là gì, và bạn làm thế nào để biết?
:::
