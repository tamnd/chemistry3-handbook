---
title: Ai mang gì, và ai nói thế
source: content/F2-laboratory-practice-and-safety/03-eyes-hands-and-air/07-who-says-so.md
source_hash: c30616db
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính, hoặc bút chì và máy tính bỏ túi. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là chúng tôi tính bằng một chương trình.

## Câu hỏi

Năm 2012, các nhà nghiên cứu được hỏi về an toàn trong phòng thí nghiệm của họ. Trong những người trả lời ở trường đại học, 61 phần trăm nói rằng họ đeo kính bảo hộ. Ở doanh nghiệp là 83 phần trăm, và ở phòng thí nghiệm của nhà nước là 76. Doanh nghiệp có thật sự tốt hơn nhà nước không, hay bảy điểm ấy là từ trên trời rơi xuống? Và nếu tất cả mọi người đều trả lời thì các con số có như thế không?

::: lab lab:eha-who-wears (Ai mang gì) {kind=data data=lab-habits-2016}

Đây là các phần trăm in trong bản tóm tắt của bài báo [@schroeder2016]. Dòng cuối là một thói quen khác. Đó là một mẫu phiếu do cơ quan phát, trên đó người ta đánh giá các rủi ro *trước* một thí nghiệm.

| | Đại học | Nhà nước | Doanh nghiệp |
| --- | --- | --- | --- |
| Số người trả lời, $N$ | 991 | 133 | 120 |
| mặc áo choàng, % | 66 | 73 | 87 |
| đeo kính bảo hộ, % | 61 | 76 | 83 |
| đánh giá rủi ro trên mẫu phiếu ấy, % | 18 | 51 | 43 |

Thư mục `data/F2/lab-habits-2016/` của cuốn sách này có các số ấy trong một tệp. Bài báo thì không đọc miễn phí được, và chúng tôi chỉ đọc bản tóm tắt. Vì vậy có một điều là chúng tôi giả định: cả $N$ người đều trả lời từng câu hỏi.

**Việc của bạn.**

1. **Đoán trước.** Nhóm nào trong ba nhóm có con số kém chắc chắn nhất?
2. **Độ không đảm bảo của một phần trăm.** Hỏi $N$ người, và một phần $x$ trong số họ nói có. Hỏi $N$ người khác thì sẽ được một phần khác. Khoảng cách thường gặp là
   $$ u = \sqrt{\frac{x\,(1 - x)}{N}}. $$ {#eq:eha-share}
   Hãy tính cho cả chín phần. Lấy $x$ là 0,61 chứ không phải 61.
3. **Vẽ.** Vẽ chín điểm trên một thang từ 0 đến 100 phần trăm, mỗi điểm có một vạch dài $u$ về mỗi phía.
4. **Các khoảng cách.** Với mỗi thói quen, hãy so từng cặp nhóm. Độ không đảm bảo của một khoảng cách là $\sqrt{u_1^2 + u_2^2}$. Lấy khoảng cách chia cho số ấy. Dưới 2 thì gọi là "có thể do tình cờ". Từ 2 đến 3 thì gọi là "chắc không phải tình cờ". Từ 3 trở lên thì gọi là "không phải tình cờ".
5. **Ai đã không trả lời?** Hãy viết ra ba lí do khiến những người trả lời một cuộc khảo sát như thế có thể khác những người vứt nó đi. Với mỗi lí do, hãy nói nó làm cho con số 61 phần trăm quá cao hay quá thấp.
6. **Tệ nhất thì sai bao nhiêu?** Giả sử trong 100 người được hỏi chỉ có 30 người trả lời. Con số này là chúng tôi đặt ra, vì bản tóm tắt không cho biết. Cũng giả sử trong những người im lặng chỉ có 40 phần trăm đeo kính bảo hộ. Vậy phần trăm thật là bao nhiêu? Hãy so độ sai với $u$ ở bước 2.

:::

## So sánh

Hãy tự làm trước. Rồi so hình của bạn với @fig:eha-lab-who-wears.

::: figure fig:eha-lab-who-wears {fig=f2-03-lab-who-wears width=0.9}
Chín phần trăm, mỗi điểm có một vạch dài một độ không đảm bảo chuẩn về cả hai phía. Vạch của nhóm 991 người chỉ rộng hơn điểm một chút. Số liệu: Schröder và cộng sự, 2016.
:::

- **Độ không đảm bảo.** Với áo choàng, đó là ± 1,5 phần trăm cho nhóm 991 người, và ± 3,8 và ± 3,1 phần trăm cho nhóm 133 và nhóm 120 người. Với kính bảo hộ là 1,5; 3,7 và 3,4, và với mẫu phiếu là 1,2; 4,3 và 4,5. Hai nhóm nhỏ là hai nhóm kém chắc chắn. Nhóm đại học đông gấp bảy đến tám lần mà độ không đảm bảo thì chưa bằng một nửa, vì $N$ nằm dưới dấu căn.
- **Các khoảng cách.** Đây là từng khoảng cách tính bằng phần trăm, và sau đó là nó gấp mấy lần độ không đảm bảo của nó:

| | Nhà nước và đại học | Doanh nghiệp và đại học | Doanh nghiệp và nhà nước |
| --- | --- | --- | --- |
| áo choàng | 7, tức 1,7 lần | 21, tức 6,1 lần | 14, tức 2,8 lần |
| kính bảo hộ | 15, tức 3,7 lần | 22, tức 5,8 lần | 7, tức 1,4 lần |
| mẫu phiếu | 33, tức 7,3 lần | 25, tức 5,3 lần | −8, tức 1,3 lần |

Doanh nghiệp và đại học khác nhau ở cả ba thói quen, và sự tình cờ không làm được như thế. Với áo choàng ở doanh nghiệp và nhà nước thì con số là 2,8, nên khoảng cách ấy chắc không phải tình cờ. Nhưng bảy điểm giữa doanh nghiệp và nhà nước về kính bảo hộ thì có thể do tình cờ. Phép tính của chúng ta không phân biệt được hai nhóm ấy. Bản tóm tắt viết rằng doanh nghiệp tuân thủ hơn "significantly more", tức là hơn một cách có ý nghĩa thống kê, so với cả hai nhóm kia. Các tác giả có trong tay mọi câu trả lời và có thể đã dùng một phép kiểm tra tinh hơn, nên với phép tính của mình, ta không nói đúng cũng không nói sai.

- **Ai đã không trả lời.** Đây là ba lí do, và có thể bạn đã tìm được những lí do hay hơn. Người quan tâm đến an toàn thì thích trả lời các câu hỏi về an toàn. Người từng gặp tai nạn có thể im lặng, mà cũng có thể là người viết đầu tiên. Người biết mình đang làm trái một quy định có thể không muốn nói ra, dù không phải ghi tên. Lí do thứ nhất và thứ ba làm cho 61 phần trăm quá cao. Với lí do thứ hai thì không ai biết nó lệch về phía nào.
- **Tệ nhất thì sai bao nhiêu.** Phần trăm thật sẽ là $0{,}30 \times 61 + 0{,}70 \times 40 = 46$ phần trăm, kém con số trong bảng 15. Độ sai ấy gấp khoảng mười lần 1,5 phần trăm ở bước 2.

**Bạn kết luận được gì?** Độ không đảm bảo $u$ ở bước 2 là thành thật, và nó trả lời một câu hỏi nhỏ: sự tình cờ làm gì khi ta hỏi $N$ người? Nó không biết gì về những người im lặng. Nếu có gấp mười lần số câu trả lời thì $u$ nhỏ đi khoảng ba lần, còn 15 phần trăm kia vẫn nằm nguyên ở đó. Bạn sẽ gặp lại cặp này ở Chương 4: đó là độ tản và độ chệch của mười lần rót.

Và từ tờ giấy đến bàn thí nghiệm còn một bước nữa. Cả chín con số đều là điều người ta *nói*. Cũng bản tóm tắt ấy cho biết rằng ở trường đại học, người ta theo quy định nhiều hơn khi có người trông coi.

Bây giờ hãy nhìn dòng cuối của bảng bằng con mắt của @sec:eha-five-steps. Kính bảo hộ ở bậc thấp nhất, còn mẫu phiếu là chỗ có người nghĩ đến những bậc cao hơn. Ở trường đại học, 61 phần trăm nói rằng họ đội mũ bảo hiểm, và 18 phần trăm nói rằng họ ngó lên cái kệ, theo mẫu phiếu của cơ quan. Trong những người còn lại, có thể vài người vẫn làm thế mà không cần phiếu. Tiếp theo, bạn muốn hỏi họ điều gì?

## Thay đổi một điều

- Phải hỏi bao nhiêu người để biết một phần trăm ở gần 61 với độ không đảm bảo ± 1 phần trăm? Chúng tôi tính được khoảng 2400.
- Gộp cả 1244 người thành một nhóm. Bao nhiêu phần trăm trong số họ đeo kính bảo hộ? Chúng tôi tính được 65 phần trăm. Rồi lấy trung bình cộng của ba con số trong bảng, thì được 73. Bạn sẽ in con số nào lên báo, và trong con số ấy thì nhóm nào có tiếng nói lớn nhất?
- Đứng mười phút bên một con đường dành cho xe đạp hay một công trường xây dựng và đếm số người đội mũ bảo hiểm, từ một chỗ an toàn và không ghi tên ai cả. Tính $u$. Rồi tự hỏi vào giờ ấy thì ai đi xe, và ai không đi.
