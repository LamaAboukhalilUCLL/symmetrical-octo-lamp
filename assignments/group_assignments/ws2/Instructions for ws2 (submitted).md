**I would advise** to:

- look at https://docs.ultralytics.com/
- get familiar with yolo in python by playing around with detection of objects already known by the pretrained yolo models (person / car /... ect) in images.
- try object 'tracking'   (using the same objects) but this time in a movie.
- look at how you can fine tune yolo models to enable them to detect/track 'new' objects  (an object of your choice for which you have or find enough (labeled?) images.)
- gather images from gas-bottles and label them using [Leading Image & Video Data Annotation Platform | CVAT](https://www.cvat.ai/)   or Roboflow or alike.
- use these labelled images to train a model to detect gas-bottles
  

**You have to**  per group submit

- a report with +-
- a second iteration on how you design your test setup ( how would a practical implementation look like? You will not be asked to actually implement it...but you need to have an idea waht you are working toward to be able to verify wheter technology is ready for it.) ...
- a second iteration on the performance criteria you have in mind to evaluate whether technology is ready to help primagaz. ( think about what probably is important for them)
- the progress you made on bottle detection
- which model did you use
- which data did you use
- which performance was reported by the ultralytics training tools?
- the issues you encountered
- your findings
- an example (movie or images) that demonstrate how you succeeded (or failed?) to detect bottles?
- questions: (dont foget to indicate explicetly for whom the questions are.for Primagaz or for the lector.)


Note 1: It is more important that you demonstrate that you been playing around with the tools ( ultralytics / labeling software), trying to understand how they work  than that you achieve decent bottle tracking performance!

Note 2: if you have urgent questions, or want to get answers more early then only after submission of the report -> send an email, file a git issue ,...walk by (if you can find us),...

Note 3: Within the scope of the 10 Workshops...a software only prototype is sufficient. No on-site test will be required.

  

Hint 1: Work with small models. (later you may try larger ones..if you laptop can deal with them).

Hint 2: Use short videos... to keep things practical.

  

When I executed the project 2 years ago... I quickly tried yolo detection/tracking using the following video's on youtube :

-https://youtu.be/PtKnRpGvPM4

-https://youtu.be/UH-u0g3B8Pw

But : Be creative/smart in finding/creating /getting your hands on bottle video's/images !!

  

As this is assignment is quite large, you get **'2' weeks** time for this one.

  

**Optionally**  (as there are 2 weeks to be spend):

- some team members can start playing around with text detection / OCR.....as you will need that further down the road.



Have fun with exploring computer vision!