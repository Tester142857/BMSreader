BMSreader.py
=
### What Is It?

This is a python program designed for Windows users that reads, extracts and calculates the rhythm map of a chart file in accordance to BMS data storing formats.

> I deliberately avoided non-native libraries, so you should be able to use it without any pip shenanigans if you have python runtime installed.

### Convention of this README.md

All outputs in text-form of this program have either 4 spaces or a pipe followed by 3 spaces as one indentation.

In the sample text below, all contents within a pair of square brackets will change depending on the context and all contents after a hash sign(#) only serve as an annotation.

### Running the Program

To run this program, simply open the command prompt at the directory where this program is located and type in
```
python BMSreader.py
```
Then you will be prompted with a pop-up window where you can select the file or the files you want to analyze.

Note that this program defaults to filter out all file extensions other than *.bms* and *.bme*, but you can manually choose to show those files in the pop-up menu. They might not work though.

*If you find such a format that should be supported (i.e. complies to the BMS file standards) but isn't, feel free to submit an Issue.*

If the program completes all tasks with no errors, it will print this in the command prompt window:
```
Selected file(s):
    [filename with the original extension]
        Bars [numbers] have irregular measurements!    # this may show up
        Successfully parsed as [filename with the extension changed to .txt] .
    [... so on]
```

*If it doesn't and returns an exception instead:*
```
Selected file(s):
    [filename with the original extension]
        Exception: [an exception].
```
*please submit an Issue and make sure to include the file you tried to use it on or at least a link to it in the Issue description.*

However, if this is caused by you feeding it a file of a wrong format, do not blame on me for that.

### Output

For each successfully analyzed *.bms* or *.bme* file, a *.txt* file with the same name will be generated **in the same directory**. This *.txt* file contains information of **measurement changes**, **BPM changes** and the thing I call **the Rhythm Map** all according to the BMS notation, which means it might not be accurate and necessary when viewed from the music perspective.

A singular *.txt* file looks like this:
```
*=========================== MEASUREMENTS

Bar [number]: [a measurement such as 3/4]    # if the measurement is regular, it will always appear in the form of [some number]/4
Bar [number]: [a measurement such as 15/16]?    # this bar has irregular measurement but the program found an approximation with an error of less than 10^-6
Bar [number]: [a measurement such as 51/57]? ([a float number])    # same but the program only found an approximation with an error of less than 10^-3
Bar [number]: [a float number]    # it only tries with integer denominators less or equal to 192, after that the attempt ends
[... so on]



*=========================== BPM INFORMATION

Bar [number] ([the measurement of this bar]):
|   Beat [number]:
|   |   [a fraction of the beat]: [bpm number]
|   |   [... so on]
|   [... so on]
Bar [number]*:    # an asterisk(*) indicates an irregular measurement within this bar
|   [a fraction of the bar]: [bpm number]
|   [... so on]
[... so on]



*=========================== RHYTHM MAP

[the alleged name of one texture]:
    [sub-components]:    # sometimes the name can be further devided and sorted
    |   Bar [number] ([the measurement of this bar]):
    |   |   Beat [number]:
    |   |   |   [a fraction of the beat]: [the file name of the sound which is played at this exact time, without the extension]
    |   |   |   [... so on]
    |   |   [... so on]
    |   [... so on]
    [... so on]
[the alleged name of one texture]:    # and sometimes it can't
    Bar [number]*:    # an asterisk(*) indicates an irregular measurement within this bar
    |   [a fraction of the bar]: [the file name of the sound which is played at this exact time, without the extension]
    |   [... so on]
    [... so on]
[... so on]

*: This bar has a measure of a none integer value. If intentional, see "Soft Landing in BMS"; if not, it might be caused by measurements that aren't based on quarter notes, such as 7/8. To avoid ambiguity, the possible measurement is not given.    # appears at the end of file when there exists any bar with irregular measurement

```
[*Soft Landing*, a.k.a. *ソフラン*.](https://ja.wikipedia.org/wiki/%E3%82%BD%E3%83%95%E3%83%A9%E3%83%B3) (The third definition on the page.)

The rest is up to your interpretation.

### Words from the Programmer

I hope this program can save your time figuring out whatever complex rhythm of a BMS song you're having trouble with : ]

DoDddsqa, 2026
