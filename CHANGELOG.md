# Changelog

What changes for people who use Teruji, newest first. The form is [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.1] - 2027-01-02

- When Teruji cannot test a project, `teruji profile look` says what it sees there, what is supported and what is planned. It prints a link that fills in an issue on GitHub, which you can read and change before you send it. The link holds no name, path or text from your project.
- The docs are on [docs.teruji.dev](https://docs.teruji.dev) now.
- Two Terujis that start at the same moment no longer stop each other while they clear what earlier runs left in Docker.
- Text from a project can no longer pass for Teruji's own output: hidden characters, and line breaks in names and rules, show as marks that you can see. Update if you use Teruji on projects that you didn't write.

## [0.1.0] - 2027-01-02

Makes your code keep its promises. Tests what your app promises, fixes and revalidates the broken pieces, and keeps the promise.

The first release:

- `teruji try` finds a planted bug in a sample app. It needs Docker, and no API key.
- `teruji profile guide` tells your coding agent how to write a profile: what your docs promise, with a test for each promise.
- `teruji run` tests the promises in your profile on your app, in Docker. It only finds bugs.
- `teruji run --fix` also lets [the model](https://docs.teruji.dev/limits#where-your-code-goes) write fixes. That needs your own API key, costs money and sends your code to the company that runs the model. Plain code decides which fix is kept. The fixes are commits on a separate branch.
- Each run writes a report, and a page that you can follow in a browser.
- `teruji pull-request` opens a pull request with the fixes of a run, with your own GitHub login. It shows you the text first, and asks.

It works with API backends for now. [What works today](https://docs.teruji.dev/limits#what-works-today)
