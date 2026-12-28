---
title: Suýt đúng
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/07-near-misses.md
source_hash: 173cbcc0
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, hình vuông của @fig:cdn-two-forms và các con số của trang này.

## Câu hỏi {#sec:rbs-misses-question}

Một lỗi trên một nghìn là giá trị trung bình của mọi từ. Có phải mọi từ đều gặp nguy như nhau? Tôi đoán rằng từ tệ nhất kém từ tốt nhất ______ lần.

::: lab lab:rbs-near-misses (Suýt đúng) {kind=data data=B3/genetic-code}

Đây là các tỉ lệ lỗi đo được trong tế bào sống. Mỗi lần như thế, một RNA vận chuyển ngồi xuống một từ không phải của nó. Các anticodon đứng từ 3′ đến 5′, để bạn viết được chúng ở dưới từ.

| | Từ | Cái đã đến | Anticodon của nó | Lỗi cho một từ |
| --- | --- | --- | --- | ---: |
| a | UGG, Trp | Cys | 3′-ACG-5′ | 3 đến 4 trên 1000 [@bouadloun1983] |
| b | CGU hoặc CGC, Arg | Cys | 3′-ACG-5′ | 1 trên 1000 [@bouadloun1983] |
| c | GGA, Gly | Glu | 3′-CUU-5′ | 1 trên 10 000 [@joshi2018] |
| d | lỗi hiếm nhất của nó | Glu | 3′-CUU-5′ | 1 trên 1 000 000 [@joshi2018] |
| e | hiếm nhất còn thấy được | vài loại | vài loại | 1 trên 500 000 [@manickam2014] |

Hàng a và b là của *E. coli*. Hàng c và d là của nấm men. Bài báo đứng sau hàng b nêu tên amino acid, nhưng phần tóm tắt của nó không nêu tên từ. Chúng tôi đã chọn hai từ khớp nhất với anticodon.

**Việc của bạn.**

1. **Tìm cặp xấu.** Với các hàng a, b và c, viết anticodon ở dưới từ. Đánh dấu cặp không khớp. Nó đứng ở chữ thứ mấy trong ba chữ?
2. **Trải ra.** Vẽ một vạch dài với các dấu ở $10^{-6}$, $10^{-5}$, $10^{-4}$, $10^{-3}$ và $10^{-2}$. Đặt cả năm hàng vào đó. Hàng tệ nhất kém hàng tốt nhất bao nhiêu lần?
3. **Mọi láng giềng.** Anticodon 3′-CUU-5′ thuộc về GAA. Hãy viết ra chín từ khác GAA ở một chữ. Với mỗi từ, viết cặp không khớp, và tra amino acid.
4. **Một quy tắc.** Năm 2014, một nhóm thấy rằng các lỗi thường gặp nhất có một trong ba cặp xấu: U với U, U với C, hoặc U với G. Trong ribosome, ba cặp này có thể mang gần đúng hình dạng của một cặp thông thường [@manickam2014]. Đánh dấu những từ trong danh sách của bạn gặp nguy theo quy tắc này.
5. **Thử quy tắc.** Các hàng a, b và c có theo nó không?
6. **Một giá trị trung bình giấu điều gì.** Tự đặt ra: một lời nhắn có 300 từ. Năm từ có tỉ lệ lỗi 1 trên 1000, và 295 từ có tỉ lệ lỗi 1 trên 100 000. Bạn chờ đợi bao nhiêu lỗi trong một chuỗi? Tỉ lệ nào trong số đó đến từ năm từ kia?
:::

::: figure fig:rbs-data-misses {fig=b3-09-data-near-misses width=1}
Các hàng a đến e trên một thang. Dải xám là khoảng thông thường của các giá trị trung bình.
:::

## Hãy so sánh {#sec:rbs-misses-compare}

*Bước 1.* Ở hàng a, đó là G với G ở chữ thứ ba. Ở hàng b, đó là C với A ở chữ thứ nhất. Cặp U hoặc C với G ở chữ thứ ba thì được phép (@sec:cdn-wobble). Ở hàng c, đó là G với U ở chữ thứ hai.

*Bước 2.* Từ $10^{-6}$ đến 3 hoặc $4 \times 10^{-3}$ là một thừa số 3000 đến 4000. Nhưng đừng coi con số ấy quá nặng. Hai đầu của nó đến từ hai sinh vật và hai cách đếm.

*Bước 3 và 4.*

| Chữ bị đổi | Từ, cặp xấu, amino acid |
| --- | --- |
| thứ nhất | **UAA** U với C, hết; CAA C với C, Gln; AAA A với C, Lys |
| thứ hai | **GUA** U với U, Val; **GCA** C với U, Ala; **GGA** G với U, Gly |
| thứ ba | **GAU** U với U, Asp; **GAC** C với U, Asp; GAG G với U, Glu |

GAG không phải là lỗi, vì nó là một từ thứ hai của Glu. Vậy còn tám từ, và sáu trong số đó gặp nguy theo quy tắc. Nhưng chỉ một từ, GGA, có lỗi thường gặp nhất trong phép thử [@joshi2018].

*Bước 5.* Chỉ hàng c theo. Hai hàng tệ nhất có những cặp mà quy tắc không cho phép. Quy tắc sai, hay các con số cũ là chuyện khác? Chúng đến từ những năm khác nhau và những phương pháp khác nhau. Chúng tôi chỉ đọc phần tóm tắt của các bài báo này, nên không thể quyết định thay bạn. *Hãy ghi nó lại là còn bỏ ngỏ.* Đó cũng là một kết quả.

*Bước 6.* Năm từ cho 0,005 lỗi và 295 từ kia cho 0,00295, cộng lại là 0,008. Vậy 63 % số lỗi đến từ chưa đến 2 % số từ. Giá trị trung bình cho một từ là 1 trên 38 000, và hầu như không từ nào có nó. Một bài tổng quan năm 2019 nói đúng điều này về các tế bào thật. Các lỗi chia thành hai hạng, một ít lỗi thường gặp và nhiều lỗi hiếm, và một giá trị trung bình cho tất cả thì gây hiểu lầm [@joshi2019].

## Những từ nào gặp nguy? {#sec:rbs-misses-danger}

Hai điều gặp nhau ở đây. Điều thứ nhất bạn đã biết: phải có một láng giềng mà cặp xấu của nó trốn được trong hình dạng của một cặp tốt. Đó là chuyện của ba cặp.

Điều thứ hai là chuyện của số lượng. Hãy nghĩ đến một từ mà RNA vận chuyển riêng của nó hiếm trong tế bào. Khi đó vị trí A trống lâu hơn, và những cái gần đúng có nhiều lần thử hơn. Năm 2007, người ta thấy điều này ở *E. coli*: nếu có ít RNA vận chuyển đúng thì lỗi thường xuyên hơn [@kramer2007]. Phép thử không kém đi. *Có ít ứng viên đúng hơn để vào chỗ ấy.*

Vậy tỉ lệ lỗi thuộc về một từ trong một tế bào nhất định, chứ không thuộc về riêng ribosome.

## Các con số này không nói được điều gì {#sec:rbs-misses-limits}

Chúng nói một lỗi xảy ra thường xuyên đến đâu. Chúng không nói lỗi ấy gây ra điều gì. Một amino acid sai trên bề mặt protein có thể không làm gì, còn cũng amino acid ấy trong trung tâm hoạt động có thể làm ngừng mọi việc.

Chúng cũng không cho bạn biết điều gì là điển hình. Người ta đo ở nơi nhìn thấy được gì đó. Tryptophan chỉ đứng một lần trong protein của hàng a, và nhờ vậy mới đếm được. Những từ mà không ai thử được thì không có trong bảng.
