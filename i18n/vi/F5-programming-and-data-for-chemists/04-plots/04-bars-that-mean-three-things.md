---
title: Thanh sai số có ba nghĩa
source: content/F5-programming-and-data-for-chemists/04-plots/04-bars-that-mean-three-things.md
source_hash: 78a086bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên trang giấy có một trung bình, một vạch mảnh đi qua nó, ở mỗi đầu vạch có một gạch ngắn. Gần như bài báo nào cũng có những vạch như thế, và người ta gọi chúng là *thanh sai số*. Chúng cho bạn biết điều gì? Nếu không có lời thì chẳng cho biết gì.

## Một nhóm, ba thanh {#sec:plt-three-bars}

Hãy lấy mười số đo của một mẫu: 7, 8, 8, 9, 10, 10, 11, 12, 12 và 13 mg. Trung bình của chúng là 10 mg. Giờ có người hỏi bạn "thanh sai số". Thanh nào?

::: figure fig:plt-three-bars {fig=f5-04-one-bar-three-meanings width=1}
Mười số đo bịa ra, và ba thanh mà người ta vẽ ở trung bình của chúng. Cả ba được tính từ cùng mười con số.
:::

Bạn tính được từng thanh bằng bút chì.

1. *Độ phân tán của các số đo.* Bình phương của các khoảng cách đến trung bình cộng lại được 36, và $\sqrt{36/9} = 2{,}0$ mg. Đó là độ lệch chuẩn. Nó cho biết một số đo *đơn lẻ* thường nằm cách trung bình bao xa.
2. *Độ không đảm bảo của trung bình.* $2{,}0/\sqrt{10} = 0{,}63$ mg. Đó là độ lệch chuẩn của trung bình (@eq:sca-mean-of-many). Nó cho biết *trung bình* này có thể nằm cách bao xa so với trung bình bạn sẽ có nếu đo mãi không ngừng.
3. *Khoảng tin cậy 95 phần trăm.* Với mười số đo, nó rộng gấp 2,26 lần thanh thứ hai, tức là $\pm 1{,}4$ mg (@law:rep-few-readings). Cứ 100 thí nghiệm như thế thì trong 95 thí nghiệm, khoảng làm theo cách này chứa giá trị thật, nếu phương pháp không có độ chệch.

Thanh dài nhất dài hơn ba lần thanh ngắn nhất. Ai muốn trông có vẻ chính xác thì vẽ thanh thứ hai và không nói gì. Trong các bài báo sinh lí học có đồ thị cột, 78 phần trăm vẽ trung bình cùng với sai số chuẩn của nó, tức là số 2 của chúng ta [@weissgerber2015]. Chúng tôi không nói rằng có ai muốn lừa dối. Nhưng những bài ấy cho thấy trung bình được biết rõ đến đâu, còn nhiều người đọc sẽ tưởng vạch ấy là độ phân tán.

::: figure fig:plt-bar-words {fig=f5-04-bar-with-words width=1}
Hai chú thích cho cùng một điểm với thanh của nó. Chú thích thứ hai nói có bao nhiêu số đo và thanh ấy là gì.
:::

Chữa bệnh này chỉ tốn một câu. Câu ấy nêu loại thanh và số lượng số đo, như ở bên phải của @fig:plt-bar-words. Trong một danh sách quy tắc nổi tiếng dành cho các nhà sinh học, quy tắc đầu tiên đòi đúng điều này [@cumming2007]. Một hình thiếu câu ấy thì được trả về cho tác giả. Đây không phải chuyện văn phong, vì thiếu câu ấy thì không đọc được con số (@sec:rep-bars).

## Bạn cần thanh nào? {#sec:plt-which-bar}

Hãy hỏi xem câu bạn viết nói về cái gì. Về các mẫu, hay về trung bình?

"Các viên thuốc trong lô này khác nhau" là câu nói về các viên thuốc. Nó cần độ lệch chuẩn, hoặc tốt hơn nữa là tất cả các điểm. "Lô này có 10 mg trong mỗi viên" là câu nói về trung bình, và nó cần một trong hai thanh còn lại.

Ba thanh cũng cư xử khác nhau khi bạn đo tiếp. @fig:plt-more vẽ cùng một loại mẫu với 4, 10, 40 và 160 số đo.

::: figure fig:plt-more {fig=f5-04-more-readings-shorter-bar width=1}
Nhiều số đo hơn. Độ phân tán vẫn như cũ, còn trung bình được biết rõ hơn.
:::

Các thanh màu xám không ngắn đi. Cái cân không bớt dao động vì bạn dùng nó nhiều hơn. Các thanh màu xanh co lại theo căn bậc hai: từ 4 đến 160 số đo thì ngắn đi $\sqrt{40} = 6{,}3$ lần. Vì vậy một thanh ngắn thuộc loại thứ hai có thể có hai nghĩa, một phương pháp ít phân tán hoặc một người kiên nhẫn. Chỉ có số lượng số đo mới cho bạn biết là nghĩa nào.

Nếu một bài báo cho bạn một trong ba thanh cùng với số $n$, bạn tính được các thanh kia. Chẳng hạn người ta nói thanh $\pm 0{,}5$ mg là độ không đảm bảo của trung bình từ 16 số đo. Khi đó độ lệch chuẩn là $0{,}5 \times \sqrt{16} = 2{,}0$ mg.

::: pitfall pit:plt-three-readings (Ba số đo và một thanh)
Ba số đo là cái nền yếu cho bất cứ thanh nào trong ba thanh. Cứ khoảng năm lần thì có một lần độ lệch chuẩn của chúng ra chưa đến một nửa giá trị đáng có (@sec:sca-price nói thêm về chuyện này). Hãy vẽ ba vòng tròn, và ai cũng thấy bạn có gì. Danh sách quy tắc nói trên cũng bảo như thế [@cumming2007].
:::

## Những thanh chạm nhau {#sec:plt-touch}

Hai trung bình đứng cạnh nhau, mỗi trung bình có thanh của mình. Nhiều người có một quy tắc nhanh cho việc này: thanh chồng lên nhau thì không có khác biệt, giữa hai thanh có khe hở thì có khác biệt. Trong tập sách về đo lường, bạn đã thấy vì sao quy tắc ấy hỏng (@der:rep-overlap). Đây là hai cặp mà bạn sẽ xét sai nếu dùng nó.

::: figure fig:plt-overlap {fig=f5-04-overlap-is-no-test width=1}
Hai cặp trung bình, mỗi trung bình từ mười số đo có độ lệch chuẩn 2,0 mg. Bên cạnh mỗi cặp là hiệu của nó, với khoảng tin cậy 95 phần trăm.
:::

Bên trái, các thanh là khoảng tin cậy 95 phần trăm, và chúng chồng lên nhau. Hai trung bình chênh nhau 2,2 mg. Hiệu này có khoảng của riêng nó, $\pm 1{,}9$ mg, và số 0 không nằm trong đó. Vậy khác biệt là rõ ràng. Bên phải, các thanh là độ không đảm bảo của trung bình, và giữa chúng có khe hở. Hai trung bình chênh nhau 1,5 mg, khoảng lại là $\pm 1{,}9$ mg, và số 0 nằm hẳn bên trong. Khác biệt không rõ ràng.

::: misconception mis:plt-touch (Thanh chạm nhau nghĩa là không có khác biệt)
*Người ta nghĩ:* các thanh chồng lên nhau, vậy hai mẫu như nhau.

*Thật ra:* một thanh thuộc về *một* trung bình. Câu hỏi thì về hiệu của hai trung bình, và hiệu ấy có độ không đảm bảo riêng. Sai số của hai trung bình không cùng lúc đi đến tận đầu thanh của mình, vì thế ta cộng các bình phương chứ không cộng các chiều dài. Hãy tính hiệu, cho nó một thanh, rồi nhìn xem số 0 nằm ở đâu (@eq:rep-clear). Tốt hơn nữa, hãy vẽ thanh này vào đồ thị.

Và cả khi số 0 nằm bên trong, hai mẫu vẫn chưa chắc đã như nhau (@sec:plt-touch). Bạn chỉ biết rằng mười số đo không phân biệt được chúng.

Chúng tôi chưa đọc nghiên cứu nào đếm xem bao nhiêu người xét theo cách ấy. Tập sách về đo lường nói kĩ hơn về chuyện này (@mis:rep-overlap).
:::

::: figure fig:plt-check-bars {fig=f5-04-check-bars width=1}
Dùng cho phần tự kiểm tra: mười sáu số đo bịa ra có độ lệch chuẩn 2,0 mg, và trung bình của chúng với một thanh.
:::

::: check chk:bars-that-mean-three-things
1. Thanh trong @fig:plt-check-bars đi từ 9,5 đến 10,5. Nó là thanh nào trong ba thanh?
2. Một chú thích ghi "trung bình ± độ lệch chuẩn, $n = 25$", và thanh là $\pm 0{,}40$ mg. Thanh cho độ không đảm bảo của trung bình dài bao nhiêu?
3. Một người bạn đo 100 lần thay vì 4 lần và mong độ lệch chuẩn nhỏ đi. Bạn ấy sẽ thấy gì?
4. Các thanh của hai trung bình là khoảng tin cậy 95 phần trăm, và chúng không chồng lên nhau. Khác biệt có rõ ràng không?
:::
