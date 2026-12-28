---
title: Ghi chú
source: content/A3-instrumental-analysis/10-mass-spectrometers/notes.md
source_hash: 5730f4b9
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

*Đo thật.* Các pic của caffeine ở ba năng lượng lấy từ các bản ghi EA030303, EA030305 và EA030307 của MassBank, do Eawag đo [@eawagcaffeine]. Chúng tôi chép lại các danh sách và không thay đổi gì. Các chiều cao thuộc về cái máy ấy và cách đặt máy của nó.

*Tính ra.* Các quãng đường tự do trung bình đến từ một công thức cho những quả cầu cứng, với quãng đường của không khí ở áp suất thường. Các thời gian bay là phép tính với định luật của cuộc đua. Với các thanh, chúng tôi giải phương trình chuyển động bằng những bước nhỏ. Chương trình nằm trong thư mục của các hình, tên là `_a3_10_model.py`, và nó cho cái đỉnh ở $q = 0{,}706$ và $a = 0{,}237$. Đầu bên phải của vùng, trên đường không có điện áp không đổi, ra 0,908. Trong bài diễn từ, Paul ghi là 0,92 [@paul1989], và chúng tôi giữ con số của mình. Các thanh, khoảng cách 4 mm từ chúng đến chỗ giữa và tần số dao động 1,5 MHz là do chúng tôi chọn.

*Mô hình.* Mọi diện tích và số đếm của các mẫu trà, cà phê và nước đều do chúng tôi đặt ra, và các ngọn đồi trong bài tập cũng vậy. Bên cạnh mỗi số liệu ấy có ghi từ "mô hình".

*Chưa đọc trọn.* Bài báo đầu tiên về các thanh thì ngắn và viết bằng tiếng Đức, và chúng tôi mới chỉ thấy tựa đề [@paul1953]. Những gì chúng tôi viết về các thiết bị đầu tiên của những người khác đến từ các trang tổng quan [@wikipediatofms2026; @wikipediaelectrospray2026; @wikipediareflectron2026].

## Ai đã nghĩ ra?

::: figure fig:msp-history-traps {fig=a3-10-history-traps width=1}
Từ cuộc đua đầu tiên của các ion đến các giải thưởng. Có những ý tưởng phải chờ rất lâu, cho đến khi đồng hồ đủ nhanh và bơm đủ mạnh.
:::

::: note {for=history}
William Stephens đề xuất cuộc đua vào năm 1946, và hai năm sau Cameron và Eggers có một thiết bị cho nó [@wikipediatofms2026]. Năm 1953 Wolfgang Paul và Helmut Steinwedel viết về một "máy đo phổ khối lượng không có từ trường" [@paul1953]. Paul đã học được cách giữ một chùm hạt lại với nhau bằng các trường, và ông thấy rằng chính các trường ấy cũng phân loại được hạt. Nhóm của ông làm một cái yên ngựa biết quay, trên đó có một viên bi thép, và ông đã mang nó theo khi đọc bài diễn từ Nobel năm 1989 [@paul1989].

Malcolm Dole phun những giọt mang điện chứa các phân tử lớn vào năm 1968. Năm 1984 Masamichi Yamashita và John Fenn ghép bộ phận phun với máy đo phổ khối lượng, và cùng năm đó một nhóm quanh Lidia Gall ở Liên Xô cũng làm được điều này. Fenn được chia giải Nobel năm 2002 [@wikipediaelectrospray2026].
:::

## Cái bát và cái yên ngựa bằng giấy

Với một tờ giấy và một viên giấy vo tròn, bạn cảm nhận được ý chính. Hãy cầm tờ giấy sao cho nó thành một thung lũng. Viên giấy từ cả hai bên đều lăn về chỗ giữa. Bây giờ hãy uốn tờ giấy để nó là thung lũng theo chiều trái phải và là ngọn đồi theo chiều trước sau. Viên giấy lăn khỏi mép trước hoặc mép sau. Hãy nghiêng nhanh tờ giấy qua lại, và bạn thấy đưa viên giấy trở về mỗi lần khó đến đâu. Việc này không cho thấy gì về các ion. Nó cho thấy vì sao một hình dạng đứng yên thì không đủ.

## Đôi lời về các từ

::: note {for=teachers}
Trong phòng thí nghiệm, một cặp khối lượng được gọi là *transition*, và việc theo dõi các cặp gọi là *selected reaction monitoring* hoặc *multiple reaction monitoring*. Theo dõi một ion là *selected ion monitoring*. Người anh em sinh đôi là *isotopically labelled internal standard* (chất nội chuẩn đánh dấu đồng vị), và phương pháp ấy là *isotope dilution* (pha loãng đồng vị). Một mẫu nuốt mất tín hiệu cho thấy *ion suppression* (sự ức chế ion hoá). Cái ống có gương là *reflectron*. Trong bài chúng tôi dùng các từ thường ngày, vì ở đây người học gặp cùng lúc sáu cái hộp, và các tên gọi có thể đến sau.

Câu hỏi đem lại nhiều nhất là câu về mẫu trắng sau một mẫu đậm. Hãy cho cả lớp viết một danh sách sáu lượt chạy cho một mẫu loãng và một mẫu đậm, rồi để bạn ngồi cạnh tìm chỗ kết quả có thể sai. Sau đó cho các em đọc câu "máy đã tìm thấy caffeine" ở ba cách viết, và hỏi các em chịu kí tên dưới câu nào.

Người học đã xem Chương 2 của A2 nghĩ đến một cuộc đua thẳng. Các thanh là điều mới với các em. Hãy dành nhiều thời gian cho @sec:msp-saddle hơn là cho phương trình chuyển động, và để các em nói thành lời ion nào mất ở hai bên và ion nào mất ở phía trên và phía dưới.
:::

## Chương này dẫn đến đâu

Chương 11 có một cái hộp nhỏ cũng cho một con số về một loại ion, với giá bằng một cuốn sách: một điện cực. Chương 12 hỏi làm sao để mẫu đủ sạch khi đến cửa. Chương 13 kiểm tra cả một phương pháp, và Chương 14 để bạn chọn. Một phân tử vỡ ra thế nào thì có trong Tập A2, Chương 4. Các phân tử lớn, những loại nguồn khác và lí do của một tín hiệu bị nuốt sẽ có trong Tập A5.

## Hãy trò chuyện

1. Một báo cáo viết "caffeine: không phát hiện". Sau câu ấy phải có gì thì bạn mới dùng được nó?
2. Hai phòng thí nghiệm đo cùng một bản ghi các mảnh, và các chiều cao khác nhau theo hệ số ba. Có phòng nào làm tồi không?
3. Một thiết bị ghi lại mọi ion suốt nhiều năm, và phần lớn không ai nhìn đến. Ai nên được phép xem lại sau này, và để làm gì?
