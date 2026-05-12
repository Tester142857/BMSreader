BMSreader.py
=
Language Selection: **Scuffed English** | [Simplified Chinese](./请读我！.md)

(lmao)

### What Is It?

This is a python program designed for the Windows operating system that reads and extracts the rhythm map from a valid *.bms* or *.bme* file (in accordance to standard BMS chart format).

**The actual program can be downloaded [**here**](https://github.com/DoDddsqa/BMSreader/blob/main/BMSreader.py).**

> I deliberately avoided non-native libraries so the user can run the program without any pip shenanigans. A python runtime environment is still required.

### Conventions of This README.md

All text-form outputs of this program have either 4 spaces or a pipe followed by 3 spaces as an indentation.

In all sample outputs below (those in code blocks), contents inside a pair of square brackets change depending on the context and contents right after a hash sign(#) only serve as an annotation. Every ordinal number is **0-indexed**. 

### Running the Program

To run this program, open the command prompt under the directory where this program is located. Type in the following command and hit enter. 
```
python BMSreader.py
```
The user will then be prompted with a pop-up window where they can select the file or the files they want to analyze.

Note that this program defaults to filter out all file extensions other than *.bms* and *.bme*, but the user can choose to show those files in the pop-up menu. They might not work though.

*If the user find such a file type that should be supported (i.e. complies to the BMS file format) but isn't, they can feel free to submit an Issue.*

If the program completes all tasks with no errors, it will print this in the command prompt window:
```
Selected file(s):
    [filename with the original extension]
        Bars [numbers] have irregular measures!    # this might show up
        Successfully parsed as [filename with the extension changed to .txt] .
    [... so on]
```

If it encounters an error during the processing of one file and returns an exception instead:
```
Selected file(s):
    [filename with the original extension]
        Exception: [an exception].
```
**please submit an Issue and include a link to the problematic file in the Issue's description.**

**However, if this is caused by the user feeding it a file of a wrong format, do not blame on me for that.**

### Output

For each successfully analyzed *.bms* or *.bme* file, a *.txt* file with the same name will be generated **under the same directory**. This *.txt* file contains **measure changes**, **BPM changes** and a comprehensible **rhythm map**. This *.txt* file derives exclusively from the original notation in the *.bms* or *.bme* file, which means it might not be accurate or necessary when viewed from a musical perspective.

A single *.txt* file looks like this:
```
*=========================== MEASURES

Bar [number]: [a measure such as 3/4]    # if the measure is regular, it will always appear in the form of [some number]/4
Bar [number]: [a measure such as 15/16]?    # this bar has irregular measure but the program found an approximation with an error of less than 10^-6
Bar [number]: [a measure such as 51/57]? ([a float number])    # same but the program only found an approximation with an error of less than 10^-3
Bar [number]: [a float number]    # it only tries with integer denominators less or equal to 192, after that the attempt ends
[... so on]



*=========================== BPM INFORMATION

Bar [number] ([the measure of this bar]):
|   Beat [number]:
|   |   [a fraction of the beat]: [bpm number]
|   |   [... so on]
|   [... so on]
Bar [number]*:    # an asterisk(*) indicates an irregular measure within this bar
|   [a fraction of the bar]: [bpm number]
|   [... so on]
[... so on]



*=========================== RHYTHM MAP

[the alleged name of one timbre/tone]:
    [sub-components]:    # sometimes the name can be further divided and sorted
    |   Bar [number] ([the measure of this bar]):
    |   |   Beat [number]:
    |   |   |   [a fraction of the beat]: [the file name of the sound which is played at this exact time, without the extension]
    |   |   |   [... so on]
    |   |   [... so on]
    |   [... so on]
    [... so on]
[the alleged name of one timbre/tone]:    # and sometimes it can't
    Bar [number]*:    # same asterisk notation
    |   [a fraction of the bar]: [the file name of the sound which is played at this exact time, without the extension]
    |   [... so on]
    [... so on]
[... so on]

*: This bar has a measure other than ?/4. If the charter did this on purpose, there could be many reasons, one of which is "Soft Landing in BMS"; if not, it might be due to a measure not based on quarter notes, such as 7/8. To avoid ambiguity, the potential measure is marked with a question mark beside it. It\'s only for reference.    # appears at the end of file when there exists any bar with irregular measure

```
[*Soft Landing*, a.k.a. *ソフラン*](https://ja.wikipedia.org/wiki/%E3%82%BD%E3%83%95%E3%83%A9%E3%83%B3) (the third definition on the page)

The rest is up to the user's interpretation.

### Words From the Programmer

I hope this program will save fan-made charters from the burden of having to manually figure out whatever complex rhythm in the BMS song they were having trouble with is : ]

Inspired by [vschartTOpez-Generator](https://github.com/ziyang51571/vschartTOpez-Generator). Follow [this talent](https://github.com/ziyang51571) for more brilliant content.

DoDddsqa, 2026
